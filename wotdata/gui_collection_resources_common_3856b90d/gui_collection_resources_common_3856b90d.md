# gui.collection.resources.common runtime API

- Module: gui.collection.resources.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:53Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### gui.collection.resources.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CollectionsCdnCacheMgr", 
    "CollectionsLocalCacheMgr", 
    "ILobbyContext", 
    "_logger", 
    "dependency", 
    "logging", 
    "makeCacheMgr"
  ]
}

### gui.collection.resources.common.CollectionsCdnCacheMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_CollectionsCdnCacheMgr__getExternalConfigUrl", 
    "_CollectionsCdnCacheMgr__lobbyCtx", 
    "_CollectionsCdnCacheMgr__onServerSettingsChanged", 
    "_CollectionsCdnCacheMgr__onSynced", 
    "_CollectionsCdnCacheMgr__packImages", 
    "_CollectionsCdnCacheMgr__tryToDownload", 
    "_CollectionsCdnCacheMgr__update", 
    "_DEFAULT_SYNC_TIMEOUT", 
    "_REQUEST_TIMEOUT", 
    "_createCache", 
    "getImagesPaths", 
    "startSync", 
    "stopSync"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCacheManager"
  ]
}

### gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__getExternalConfigUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__onServerSettingsChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__onSynced

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__packImages

- Kind: method
- Signature: (self, images)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "images"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__tryToDownload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.common.CollectionsCdnCacheMgr._createCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.common.CollectionsCdnCacheMgr.getImagesPaths

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "imagesIDs", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.common.CollectionsCdnCacheMgr.startSync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.collection.resources.common.CollectionsCdnCacheMgr.stopSync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/cdn/cache.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.collection.resources.common.CollectionsLocalCacheMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CollectionsLocalCacheMgr__IMG", 
    "_CollectionsLocalCacheMgr__packImages", 
    "getImagesPaths", 
    "startSync", 
    "stopSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.collection.resources.common.CollectionsLocalCacheMgr._CollectionsLocalCacheMgr__packImages

- Kind: method
- Signature: (self, imagesIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.CollectionsLocalCacheMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "imagesIDs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/local/cache.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.common.CollectionsLocalCacheMgr.getImagesPaths

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.CollectionsLocalCacheMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "imagesIDs", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/collection/resources/local/cache.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.collection.resources.common.CollectionsLocalCacheMgr.startSync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.CollectionsLocalCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/local/cache.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.collection.resources.common.CollectionsLocalCacheMgr.stopSync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.CollectionsLocalCacheMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/resources/local/cache.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.collection.resources.common.ILobbyContext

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

### gui.collection.resources.common.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

### gui.collection.resources.common.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

### gui.collection.resources.common.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.collection.resources.common.ILobbyContext", 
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

### gui.collection.resources.common._logger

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

### gui.collection.resources.common.makeCacheMgr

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.collection.resources.common.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__getExternalConfigUrl (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__onServerSettingsChanged (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__onSynced (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__packImages (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__tryToDownload (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__update (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.common.CollectionsCdnCacheMgr._createCache (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.common.CollectionsCdnCacheMgr.getImagesPaths (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.common.CollectionsCdnCacheMgr.startSync (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr — DECLARES_METHOD → gui.collection.resources.common.CollectionsCdnCacheMgr.stopSync (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr — INHERITS → web.cache.web_cache.BaseExternalCacheManager (Runtime class __bases__)
- gui.collection.resources.common.CollectionsLocalCacheMgr — DECLARES_METHOD → gui.collection.resources.common.CollectionsLocalCacheMgr._CollectionsLocalCacheMgr__packImages (Runtime class dictionary)
- gui.collection.resources.common.CollectionsLocalCacheMgr — DECLARES_METHOD → gui.collection.resources.common.CollectionsLocalCacheMgr.getImagesPaths (Runtime class dictionary)
- gui.collection.resources.common.CollectionsLocalCacheMgr — DECLARES_METHOD → gui.collection.resources.common.CollectionsLocalCacheMgr.startSync (Runtime class dictionary)
- gui.collection.resources.common.CollectionsLocalCacheMgr — DECLARES_METHOD → gui.collection.resources.common.CollectionsLocalCacheMgr.stopSync (Runtime class dictionary)
- gui.collection.resources.common.CollectionsLocalCacheMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.clear (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.update (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_METHOD → gui.collection.resources.common.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext — DECLARES_PROPERTY → gui.collection.resources.common.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.collection.resources.common.ILobbyContext — DECLARES_PROPERTY → gui.collection.resources.common.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.collection.resources.common.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.collection.resources.common — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.collection.resources.common — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.collection.resources.common — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:53Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 53 relationships.
