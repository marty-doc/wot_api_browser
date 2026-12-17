# holiday_ops.toy_info runtime API

- Module: holiday_ops.toy_info
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:46Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### holiday_ops.toy_info

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CurrentToyInfo", 
    "IItemsCache", 
    "ILobbyContext", 
    "R", 
    "TOY_PREFIX", 
    "ToyTypes", 
    "YEARS_INFO", 
    "_BackportToyInfo", 
    "_CommonToyInfo", 
    "_SLOT_TYPE_ORDER", 
    "_SortPriorityPart", 
    "_logger", 
    "_packSortPriority", 
    "absolute_import", 
    "collectibles", 
    "dependency", 
    "division", 
    "holiday_ops", 
    "logging", 
    "namedtuple", 
    "registerInDict", 
    "viewvalues"
  ]
}

### holiday_ops.toy_info.CurrentToyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COLLECTION_NAME", 
    "_CurrentToyInfo__sortPriority", 
    "getSortPriority", 
    "getToyObject"
  ], 
  "bases": [
    "holiday_ops.toy_info._BackportToyInfo"
  ]
}

### holiday_ops.toy_info.CurrentToyInfo.getSortPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.CurrentToyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info.CurrentToyInfo.getToyObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.CurrentToyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info.IItemsCache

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

### holiday_ops.toy_info.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.toy_info.IItemsCache"
}

### holiday_ops.toy_info.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.IItemsCache", 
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

### holiday_ops.toy_info.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.IItemsCache", 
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

### holiday_ops.toy_info.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.toy_info.IItemsCache"
}

### holiday_ops.toy_info.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.IItemsCache", 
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

### holiday_ops.toy_info.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.IItemsCache", 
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

### holiday_ops.toy_info.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.toy_info.IItemsCache"
}

### holiday_ops.toy_info.ILobbyContext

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

### holiday_ops.toy_info.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

### holiday_ops.toy_info.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.toy_info.ILobbyContext"
}

### holiday_ops.toy_info.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.ILobbyContext", 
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

### holiday_ops.toy_info.TOY_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.toy_info.ToyTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AIR_BALLOON", 
    "ALL", 
    "ATTRACTION", 
    "BALL", 
    "BRIDGE", 
    "CASTLE", 
    "COLOR_FIR", 
    "DECORATION", 
    "EXPOSITION", 
    "FERRIS_WHEEL", 
    "FLOOR", 
    "GARLAND", 
    "GARLAND_FAIR", 
    "GARLAND_FIR", 
    "GARLAND_INSTALLATION", 
    "GROUND_LIGHT", 
    "KIOSK", 
    "KITCHEN", 
    "MEGA", 
    "MEGA_FIR", 
    "MEGA_ILLUMINATION", 
    "MEGA_INSTALLATION", 
    "MEGA_TABLEFUL", 
    "PAVILION", 
    "PYRO", 
    "SACK_OWNER", 
    "SACK_OWNER_BOWL", 
    "SACK_OWNER_HAT", 
    "SACK_OWNER_HOUSE", 
    "SACK_OWNER_TOY", 
    "SCULPTURE", 
    "SCULPTURE_LIGHT", 
    "SNOW_ITEM", 
    "TABLE", 
    "TENT", 
    "TOP", 
    "TREES", 
    "USUAL_TYPES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.toy_info.YEARS_INFO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CURRENT_YEAR", 
    "CURRENT_YEAR_STR", 
    "FIRST_YEAR", 
    "YearType", 
    "_COLLECTION_KEY_BY_YEAR", 
    "_TOY_COLLECTION_BYTES_BY_YEAR", 
    "_TOY_COLLECTION_OFFSETS", 
    "_checkCorrectYearNum", 
    "_initToyCollectionOffsets", 
    "allYearsDecreasingIter", 
    "archiveYearsDecreasingIter", 
    "convertYearToNum", 
    "getCollectionKeyForYear", 
    "getToyCollectionBytesForYear", 
    "getToyCollectionMaxToyID", 
    "getToyCollectionOffsetForYear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.toy_info.YEARS_INFO._checkCorrectYearNum

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info.YEARS_INFO._initToyCollectionOffsets

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info.YEARS_INFO.allYearsDecreasingIter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info.YEARS_INFO.archiveYearsDecreasingIter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info.YEARS_INFO.convertYearToNum

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info.YEARS_INFO.getCollectionKeyForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info.YEARS_INFO.getToyCollectionBytesForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info.YEARS_INFO.getToyCollectionMaxToyID

- Kind: method
- Signature: (cls, year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info.YEARS_INFO.getToyCollectionOffsetForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info._BackportToyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDesc", 
    "getLocalKey", 
    "getName"
  ], 
  "bases": [
    "holiday_ops.toy_info._CommonToyInfo"
  ]
}

### holiday_ops.toy_info._BackportToyInfo.getDesc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info._BackportToyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info._BackportToyInfo.getLocalKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info._BackportToyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info._BackportToyInfo.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info._BackportToyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info._CommonToyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "COLLECTION_NAME", 
    "_descriptor", 
    "_itemsCache", 
    "_lobbyCtx", 
    "getDropSource", 
    "getID", 
    "getIcon", 
    "getIconName", 
    "getToyType", 
    "isInCollection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.toy_info._CommonToyInfo.getDropSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info._CommonToyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info._CommonToyInfo.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info._CommonToyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info._CommonToyInfo.getIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info._CommonToyInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "medium"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info._CommonToyInfo.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info._CommonToyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info._CommonToyInfo.getToyType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info._CommonToyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info._CommonToyInfo.isInCollection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info._CommonToyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info._SortPriorityPart

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SortPriorityPart(value, max)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "max", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### holiday_ops.toy_info._SortPriorityPart._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info._SortPriorityPart", 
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

### holiday_ops.toy_info._SortPriorityPart._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SortPriorityPart object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info._SortPriorityPart", 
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

### holiday_ops.toy_info._SortPriorityPart._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SortPriorityPart object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "holiday_ops.toy_info._SortPriorityPart", 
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

### holiday_ops.toy_info._SortPriorityPart.max

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.toy_info._SortPriorityPart"
}

### holiday_ops.toy_info._SortPriorityPart.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.toy_info._SortPriorityPart"
}

### holiday_ops.toy_info._logger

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

### holiday_ops.toy_info._packSortPriority

- Kind: function
- Signature: (descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "descriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info.namedtuple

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

### holiday_ops.toy_info.registerInDict

- Kind: function
- Signature: (registryDict, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "registryDict", 
      "keyName"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.toy_info.viewvalues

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
    "first_line": 296, 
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

- holiday_ops.toy_info.CurrentToyInfo — DECLARES_METHOD → holiday_ops.toy_info.CurrentToyInfo.getSortPriority (Runtime class dictionary)
- holiday_ops.toy_info.CurrentToyInfo — DECLARES_METHOD → holiday_ops.toy_info.CurrentToyInfo.getToyObject (Runtime class dictionary)
- holiday_ops.toy_info.CurrentToyInfo — INHERITS → holiday_ops.toy_info._BackportToyInfo (Runtime class __bases__)
- holiday_ops.toy_info.IItemsCache — DECLARES_METHOD → holiday_ops.toy_info.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.toy_info.IItemsCache — DECLARES_METHOD → holiday_ops.toy_info.IItemsCache.init (Runtime class dictionary)
- holiday_ops.toy_info.IItemsCache — DECLARES_METHOD → holiday_ops.toy_info.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.toy_info.IItemsCache — DECLARES_METHOD → holiday_ops.toy_info.IItemsCache.update (Runtime class dictionary)
- holiday_ops.toy_info.IItemsCache — DECLARES_PROPERTY → holiday_ops.toy_info.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.toy_info.IItemsCache — DECLARES_PROPERTY → holiday_ops.toy_info.IItemsCache.items (Runtime property descriptor)
- holiday_ops.toy_info.IItemsCache — DECLARES_PROPERTY → holiday_ops.toy_info.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.toy_info.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_METHOD → holiday_ops.toy_info.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.toy_info.ILobbyContext — DECLARES_PROPERTY → holiday_ops.toy_info.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.toy_info.ILobbyContext — DECLARES_PROPERTY → holiday_ops.toy_info.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.toy_info.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.toy_info.ToyTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.toy_info.YEARS_INFO — DECLARES_METHOD → holiday_ops.toy_info.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO — DECLARES_METHOD → holiday_ops.toy_info.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO — DECLARES_METHOD → holiday_ops.toy_info.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO — DECLARES_METHOD → holiday_ops.toy_info.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO — DECLARES_METHOD → holiday_ops.toy_info.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO — DECLARES_METHOD → holiday_ops.toy_info.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO — DECLARES_METHOD → holiday_ops.toy_info.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO — DECLARES_METHOD → holiday_ops.toy_info.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO — DECLARES_METHOD → holiday_ops.toy_info.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- holiday_ops.toy_info.YEARS_INFO — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.toy_info._BackportToyInfo — DECLARES_METHOD → holiday_ops.toy_info._BackportToyInfo.getDesc (Runtime class dictionary)
- holiday_ops.toy_info._BackportToyInfo — DECLARES_METHOD → holiday_ops.toy_info._BackportToyInfo.getLocalKey (Runtime class dictionary)
- holiday_ops.toy_info._BackportToyInfo — DECLARES_METHOD → holiday_ops.toy_info._BackportToyInfo.getName (Runtime class dictionary)
- holiday_ops.toy_info._BackportToyInfo — INHERITS → holiday_ops.toy_info._CommonToyInfo (Runtime class __bases__)
- holiday_ops.toy_info._CommonToyInfo — DECLARES_METHOD → holiday_ops.toy_info._CommonToyInfo.getDropSource (Runtime class dictionary)
- holiday_ops.toy_info._CommonToyInfo — DECLARES_METHOD → holiday_ops.toy_info._CommonToyInfo.getID (Runtime class dictionary)
- holiday_ops.toy_info._CommonToyInfo — DECLARES_METHOD → holiday_ops.toy_info._CommonToyInfo.getIcon (Runtime class dictionary)
- holiday_ops.toy_info._CommonToyInfo — DECLARES_METHOD → holiday_ops.toy_info._CommonToyInfo.getIconName (Runtime class dictionary)
- holiday_ops.toy_info._CommonToyInfo — DECLARES_METHOD → holiday_ops.toy_info._CommonToyInfo.getToyType (Runtime class dictionary)
- holiday_ops.toy_info._CommonToyInfo — DECLARES_METHOD → holiday_ops.toy_info._CommonToyInfo.isInCollection (Runtime class dictionary)
- holiday_ops.toy_info._CommonToyInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.toy_info._SortPriorityPart — DECLARES_METHOD → holiday_ops.toy_info._SortPriorityPart._asdict (Runtime class dictionary)
- holiday_ops.toy_info._SortPriorityPart — DECLARES_METHOD → holiday_ops.toy_info._SortPriorityPart._make (Runtime class dictionary)
- holiday_ops.toy_info._SortPriorityPart — DECLARES_METHOD → holiday_ops.toy_info._SortPriorityPart._replace (Runtime class dictionary)
- holiday_ops.toy_info._SortPriorityPart — DECLARES_PROPERTY → holiday_ops.toy_info._SortPriorityPart.max (Runtime property descriptor)
- holiday_ops.toy_info._SortPriorityPart — DECLARES_PROPERTY → holiday_ops.toy_info._SortPriorityPart.value (Runtime property descriptor)
- holiday_ops.toy_info._SortPriorityPart — INHERITS → __builtin__.tuple (Runtime class __bases__)
- holiday_ops.toy_info — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.toy_info — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.toy_info — IMPORTS → holiday_ops_common.items.collectibles (Runtime module namespace reference)
- holiday_ops.toy_info — IMPORTS → holiday_ops_common.items.holiday_ops (Runtime module namespace reference)
- holiday_ops.toy_info — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:46Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 78 relationships.
