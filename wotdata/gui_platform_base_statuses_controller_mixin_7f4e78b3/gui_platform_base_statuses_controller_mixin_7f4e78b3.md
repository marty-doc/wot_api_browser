# gui.platform.base.statuses.controller_mixin runtime API

- Module: gui.platform.base.statuses.controller_mixin
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:20Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### gui.platform.base.statuses.controller_mixin

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_CONTEXT", 
    "IItemsCache", 
    "ILobbyContext", 
    "Status", 
    "StatusEventsManager", 
    "StatusTypes", 
    "StatusesMixin", 
    "dependency", 
    "g_playerEvents", 
    "operator", 
    "partial", 
    "typing"
  ]
}

### gui.platform.base.statuses.controller_mixin.DEFAULT_CONTEXT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.platform.base.statuses.controller_mixin.IItemsCache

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

### gui.platform.base.statuses.controller_mixin.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.IItemsCache"
}

### gui.platform.base.statuses.controller_mixin.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.IItemsCache", 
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

### gui.platform.base.statuses.controller_mixin.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.IItemsCache", 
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

### gui.platform.base.statuses.controller_mixin.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.IItemsCache"
}

### gui.platform.base.statuses.controller_mixin.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.IItemsCache", 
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

### gui.platform.base.statuses.controller_mixin.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.IItemsCache", 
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

### gui.platform.base.statuses.controller_mixin.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.IItemsCache"
}

### gui.platform.base.statuses.controller_mixin.ILobbyContext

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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

### gui.platform.base.statuses.controller_mixin.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext"
}

### gui.platform.base.statuses.controller_mixin.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.ILobbyContext", 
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

### gui.platform.base.statuses.controller_mixin.Status

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_data", 
    "_type", 
    "data", 
    "isUndefined", 
    "type", 
    "typeIs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.base.statuses.controller_mixin.Status.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.Status"
}

### gui.platform.base.statuses.controller_mixin.Status.isUndefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.Status"
}

### gui.platform.base.statuses.controller_mixin.Status.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.Status"
}

### gui.platform.base.statuses.controller_mixin.Status.typeIs

- Kind: method
- Signature: (self, statusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.Status", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "statusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/status.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusEventsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_get", 
    "clear", 
    "send", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.base.statuses.controller_mixin.StatusEventsManager._get

- Kind: method
- Signature: (self, context, statusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusEventsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "context", 
      "statusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/events_mgr.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusEventsManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusEventsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/events_mgr.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusEventsManager.send

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusEventsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "status", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default_ctx>"
    ], 
    "filename": "scripts/client/gui/platform/base/statuses/events_mgr.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusEventsManager.subscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusEventsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "statusType", 
      "handler", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default_ctx>"
    ], 
    "filename": "scripts/client/gui/platform/base/statuses/events_mgr.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusEventsManager.unsubscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusEventsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "statusType", 
      "handler", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default_ctx>"
    ], 
    "filename": "scripts/client/gui/platform/base/statuses/events_mgr.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ADDED", 
    "ADD_NEEDED", 
    "CONFIRMATION_SENT", 
    "CONFIRMED", 
    "PROCESSING", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.platform.base.statuses.controller_mixin.StatusesMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "DEFAULT_STATUS", 
    "_checkIsEnabled", 
    "_checkStatusTokens", 
    "_getStatus", 
    "_getStatusTokensSettings", 
    "_onClientUpdated", 
    "_onServerSettingsChanged", 
    "_processStatusTokens", 
    "_serverSettings", 
    "_start", 
    "_stop", 
    "_updateStatus", 
    "fini", 
    "getCurrentStatus", 
    "itemsCache", 
    "lobbyContext", 
    "statusEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.base.statuses.controller_mixin.StatusesMixin._checkIsEnabled

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusesMixin._checkStatusTokens

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.base.statuses.controller_mixin.StatusesMixin._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default_ctx>"
    ], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusesMixin._getStatusTokensSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusesMixin._onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusesMixin._onServerSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusesMixin._processStatusTokens

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "validator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusesMixin._serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin"
}

### gui.platform.base.statuses.controller_mixin.StatusesMixin._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusesMixin._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusesMixin._updateStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "status", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default_ctx>"
    ], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusesMixin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusesMixin.getCurrentStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default_ctx>"
    ], 
    "filename": "scripts/client/gui/platform/base/statuses/controller_mixin.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.controller_mixin.StatusesMixin.statusEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.controller_mixin.StatusesMixin"
}

### gui.platform.base.statuses.controller_mixin.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.platform.base.statuses.controller_mixin.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.base.statuses.controller_mixin.IItemsCache — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.IItemsCache.fini (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.IItemsCache — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.IItemsCache.init (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.IItemsCache — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.IItemsCache — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.IItemsCache.update (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.IItemsCache — DECLARES_PROPERTY → gui.platform.base.statuses.controller_mixin.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.IItemsCache — DECLARES_PROPERTY → gui.platform.base.statuses.controller_mixin.IItemsCache.items (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.IItemsCache — DECLARES_PROPERTY → gui.platform.base.statuses.controller_mixin.IItemsCache.waitForSync (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.clear (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.update (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_PROPERTY → gui.platform.base.statuses.controller_mixin.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — DECLARES_PROPERTY → gui.platform.base.statuses.controller_mixin.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.statuses.controller_mixin.StatusEventsManager — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusEventsManager._get (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusEventsManager — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusEventsManager.clear (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusEventsManager — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusEventsManager.send (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusEventsManager — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusEventsManager.subscribe (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusEventsManager — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusEventsManager.unsubscribe (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusEventsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.statuses.controller_mixin.StatusTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.platform.base.statuses.controller_mixin.StatusesMixin — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusesMixin._checkIsEnabled (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusesMixin._checkStatusTokens (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusesMixin._getStatus (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusesMixin._getStatusTokensSettings (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusesMixin._onClientUpdated (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusesMixin._onServerSettingsChanged (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusesMixin._processStatusTokens (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusesMixin._start (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusesMixin._stop (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusesMixin._updateStatus (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusesMixin.fini (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.StatusesMixin.getCurrentStatus (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.StatusesMixin — DECLARES_PROPERTY → gui.platform.base.statuses.controller_mixin.StatusesMixin._serverSettings (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.StatusesMixin — DECLARES_PROPERTY → gui.platform.base.statuses.controller_mixin.StatusesMixin.statusEvents (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.StatusesMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.statuses.controller_mixin.Status — DECLARES_METHOD → gui.platform.base.statuses.controller_mixin.Status.typeIs (Runtime class dictionary)
- gui.platform.base.statuses.controller_mixin.Status — DECLARES_PROPERTY → gui.platform.base.statuses.controller_mixin.Status.data (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.Status — DECLARES_PROPERTY → gui.platform.base.statuses.controller_mixin.Status.isUndefined (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.Status — DECLARES_PROPERTY → gui.platform.base.statuses.controller_mixin.Status.type (Runtime property descriptor)
- gui.platform.base.statuses.controller_mixin.Status — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.statuses.controller_mixin.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.statuses.controller_mixin — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.platform.base.statuses.controller_mixin — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.platform.base.statuses.controller_mixin — IMPORTS → operator (Runtime module namespace reference)
- gui.platform.base.statuses.controller_mixin — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:20Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 74 relationships.
