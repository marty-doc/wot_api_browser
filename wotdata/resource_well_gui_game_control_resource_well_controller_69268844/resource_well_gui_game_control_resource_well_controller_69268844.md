# resource_well.gui.game_control.resource_well_controller runtime API

- Module: resource_well.gui.game_control.resource_well_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:50Z
- Symbols: 189
- Resources: 0

## Runtime symbols

### resource_well.gui.game_control.resource_well_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "AsyncSemaphore", 
    "DEFAULT_SEASON_NUMBER", 
    "Event", 
    "EventManager", 
    "EventsHandler", 
    "IItemsCache", 
    "ILobbyContext", 
    "IResourceWellController", 
    "PurchaseMode", 
    "RESOURCE_WELL_GAME_PARAMS_KEY", 
    "RESOURCE_WELL_PDATA_KEY", 
    "ResourceWellConfig", 
    "ResourceWellController", 
    "ResourceWellNumberRequester", 
    "ResourceWellSyncData", 
    "SimpleNotifier", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "first", 
    "g_playerEvents", 
    "getForbiddenAccountToken", 
    "iteritems", 
    "itervalues", 
    "logging", 
    "makeTupleByDict", 
    "serverSettingsChangeListener", 
    "time_utils", 
    "typing"
  ]
}

### resource_well.gui.game_control.resource_well_controller.AsyncSemaphore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_cancel", 
    "acquire", 
    "destroy", 
    "release"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

### resource_well.gui.game_control.resource_well_controller.AsyncSemaphore._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.AsyncSemaphore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "promise"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.AsyncSemaphore.acquire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.AsyncSemaphore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.AsyncSemaphore.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.AsyncSemaphore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.AsyncSemaphore.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.AsyncSemaphore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.DEFAULT_SEASON_NUMBER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### resource_well.gui.game_control.resource_well_controller.Event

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

### resource_well.gui.game_control.resource_well_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.Event", 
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

### resource_well.gui.game_control.resource_well_controller.EventManager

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

### resource_well.gui.game_control.resource_well_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventManager", 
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

### resource_well.gui.game_control.resource_well_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventManager"
}

### resource_well.gui.game_control.resource_well_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventManager", 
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

### resource_well.gui.game_control.resource_well_controller.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.game_control.resource_well_controller.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IItemsCache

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

### resource_well.gui.game_control.resource_well_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IItemsCache"
}

### resource_well.gui.game_control.resource_well_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IItemsCache", 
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

### resource_well.gui.game_control.resource_well_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IItemsCache", 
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

### resource_well.gui.game_control.resource_well_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IItemsCache"
}

### resource_well.gui.game_control.resource_well_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IItemsCache", 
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

### resource_well.gui.game_control.resource_well_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IItemsCache", 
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

### resource_well.gui.game_control.resource_well_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IItemsCache"
}

### resource_well.gui.game_control.resource_well_controller.ILobbyContext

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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext"
}

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ILobbyContext", 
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

### resource_well.gui.game_control.resource_well_controller.IResourceWellController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "config", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onEventUpdated", 
    "onNumberRequesterUpdated", 
    "onSettingsChanged", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController"
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.IResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.IResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/resource_well.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.PurchaseMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ONE_SERIAL_PRODUCT", 
    "SEQUENTIAL_PRODUCT", 
    "TWO_PARALLEL_PRODUCTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### resource_well.gui.game_control.resource_well_controller.RESOURCE_WELL_GAME_PARAMS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### resource_well.gui.game_control.resource_well_controller.RESOURCE_WELL_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ResourceWellConfig__packRewardsConfigs", 
    "defaults", 
    "getParentRewardID", 
    "getRewardConfig", 
    "getSortedRewardsByOrder", 
    "replace"
  ], 
  "bases": [
    "resource_well.helpers.server_settings._ResourceWellConfig"
  ]
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellConfig._ResourceWellConfig__packRewardsConfigs

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/helpers/server_settings.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/helpers/server_settings.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.getParentRewardID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/helpers/server_settings.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.getRewardConfig

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/helpers/server_settings.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.getSortedRewardsByOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/helpers/server_settings.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/helpers/server_settings.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "_ResourceWellController__clear", 
    "_ResourceWellController__clearNumberRequesters", 
    "_ResourceWellController__createConfig", 
    "_ResourceWellController__getInitialRemainingValues", 
    "_ResourceWellController__getRegularRewardLeftCount", 
    "_ResourceWellController__getSerialRewardLeftCount", 
    "_ResourceWellController__getTimeLeft", 
    "_ResourceWellController__initNumberRequesters", 
    "_ResourceWellController__itemsCache", 
    "_ResourceWellController__lobbyContext", 
    "_ResourceWellController__onClientUpdated", 
    "_ResourceWellController__onEventStateChange", 
    "_ResourceWellController__onEventUpdated", 
    "_ResourceWellController__onInventoryUpdated", 
    "_ResourceWellController__onRequesterUpdated", 
    "_ResourceWellController__onServerSettingsChanged", 
    "_ResourceWellController__onTokensUpdated", 
    "_ResourceWellController__setNumberInitialValues", 
    "_ResourceWellController__stop", 
    "_ResourceWellController__validateNumberRequesters", 
    "_getCallbacks", 
    "_getEvents", 
    "config", 
    "fini", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "init", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.resource_well.IResourceWellController", 
    "helpers.events_handler.EventsHandler"
  ]
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__clearNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__createConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__getInitialRemainingValues

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__getRegularRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__getSerialRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__initNumberRequesters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withStart"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onEventStateChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onEventUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onInventoryUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onRequesterUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onTokensUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__setNumberInitialValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__validateNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController"
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getAvailableRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getPurchaseMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getReceivedRewardIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardLeftCount

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardLimit

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardSequence

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardStyleID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardVehicle

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isForbiddenAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isNotStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isParentRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardCountAvailable

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardReceived

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isSeasonNumberDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.startNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellController.stopNumberRequesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/resource_well_controller.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ResourceWellNumberRequester__getChannelName", 
    "_ResourceWellNumberRequester__onClosed", 
    "_ResourceWellNumberRequester__onMessage", 
    "_ResourceWellNumberRequester__reactiveCommunication", 
    "_ResourceWellNumberRequester__subscribe", 
    "_ResourceWellNumberRequester__unsubscribe", 
    "clear", 
    "getGivenValues", 
    "getRemainingValues", 
    "getValuesLeft", 
    "isActive", 
    "isDataAvailable", 
    "setInitialValues", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__getChannelName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__onClosed

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__onMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__subscribe

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester", 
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

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.getGivenValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.getRemainingValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.getValuesLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester"
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.isDataAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.setInitialValues

- Kind: method
- Signature: (self, initialValues)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initialValues"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/number_requester.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getInitialNumberAmounts", 
    "getReward", 
    "getSeason", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/resource_well_sync_data.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/resource_well_sync_data.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/resource_well_sync_data.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getCurrentRewardID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/resource_well_sync_data.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getInitialNumberAmounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/resource_well_sync_data.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/resource_well_sync_data.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/resource_well_sync_data.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.update

- Kind: method
- Signature: (self, clientDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/feature/resource_well_sync_data.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### resource_well.gui.game_control.resource_well_controller.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.resource_well_controller.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.game_control.resource_well_controller._logger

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

### resource_well.gui.game_control.resource_well_controller.first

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

### resource_well.gui.game_control.resource_well_controller.g_playerEvents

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

### resource_well.gui.game_control.resource_well_controller.getForbiddenAccountToken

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

### resource_well.gui.game_control.resource_well_controller.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### resource_well.gui.game_control.resource_well_controller.itervalues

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
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### resource_well.gui.game_control.resource_well_controller.makeTupleByDict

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

### resource_well.gui.game_control.resource_well_controller.serverSettingsChangeListener

- Kind: function
- Signature: (*configKeys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3227, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- resource_well.gui.game_control.resource_well_controller.AsyncSemaphore — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.AsyncSemaphore._cancel (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.AsyncSemaphore — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.AsyncSemaphore.acquire (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.AsyncSemaphore — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.AsyncSemaphore.destroy (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.AsyncSemaphore — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.AsyncSemaphore.release (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.AsyncSemaphore — INHERITS → wg_async.AsyncObject (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.EventManager — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.EventManager.clear (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.EventManager — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.EventManager.register (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.EventManager — DECLARES_PROPERTY → resource_well.gui.game_control.resource_well_controller.EventManager.hasAnyListener (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.EventsHandler — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.EventsHandler._getCallbacks (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.EventsHandler — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.EventsHandler._getEvents (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.EventsHandler — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.EventsHandler._getListeners (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.EventsHandler — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.EventsHandler._getRestrictions (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.EventsHandler — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.EventsHandler._subscribe (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.EventsHandler — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.EventsHandler._unsubscribe (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.Event — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.Event.clear (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.IItemsCache — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IItemsCache.fini (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IItemsCache — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IItemsCache.init (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IItemsCache — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IItemsCache — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IItemsCache.update (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IItemsCache — DECLARES_PROPERTY → resource_well.gui.game_control.resource_well_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.IItemsCache — DECLARES_PROPERTY → resource_well.gui.game_control.resource_well_controller.IItemsCache.items (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.IItemsCache — DECLARES_PROPERTY → resource_well.gui.game_control.resource_well_controller.IItemsCache.waitForSync (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.clear (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.update (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_PROPERTY → resource_well.gui.game_control.resource_well_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — DECLARES_PROPERTY → resource_well.gui.game_control.resource_well_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — DECLARES_PROPERTY → resource_well.gui.game_control.resource_well_controller.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.IResourceWellController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.PurchaseMode — INHERITS → enum.Enum (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.ResourceWellConfig — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellConfig._ResourceWellConfig__packRewardsConfigs (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellConfig — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.defaults (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellConfig — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.getParentRewardID (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellConfig — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.getRewardConfig (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellConfig — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.getSortedRewardsByOrder (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellConfig — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellConfig.replace (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellConfig — INHERITS → resource_well.helpers.server_settings._ResourceWellConfig (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__clear (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__clearNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__createConfig (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__getInitialRemainingValues (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__getRegularRewardLeftCount (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__getSerialRewardLeftCount (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__getTimeLeft (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__initNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onClientUpdated (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onEventStateChange (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onEventUpdated (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onInventoryUpdated (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onRequesterUpdated (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onServerSettingsChanged (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__onTokensUpdated (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__setNumberInitialValues (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__stop (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._ResourceWellController__validateNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._getCallbacks (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController._getEvents (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.fini (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.init (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.onAvatarBecomePlayer (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.onDisconnected (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.onLobbyInited (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — DECLARES_PROPERTY → resource_well.gui.game_control.resource_well_controller.ResourceWellController.config (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.ResourceWellController — INHERITS → skeletons.gui.resource_well.IResourceWellController (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__getChannelName (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__onClosed (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__onMessage (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__subscribe (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester._ResourceWellNumberRequester__unsubscribe (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.clear (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.getGivenValues (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.getRemainingValues (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.getValuesLeft (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.isDataAvailable (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.setInitialValues (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.start (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.stop (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester — DECLARES_PROPERTY → resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester.isActive (Runtime property descriptor)
- resource_well.gui.game_control.resource_well_controller.ResourceWellNumberRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.clear (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getBalance (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getInitialNumberAmounts (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getReward (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.getSeason (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData.update (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.ResourceWellSyncData — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller.SimpleNotifier — DECLARES_METHOD → resource_well.gui.game_control.resource_well_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- resource_well.gui.game_control.resource_well_controller.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- resource_well.gui.game_control.resource_well_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- resource_well.gui.game_control.resource_well_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- resource_well.gui.game_control.resource_well_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- resource_well.gui.game_control.resource_well_controller — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- resource_well.gui.game_control.resource_well_controller — IMPORTS → logging (Runtime module namespace reference)
- resource_well.gui.game_control.resource_well_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:50Z | runtime_introspection | Read-only REPL inventory: 189 symbols and 184 relationships.
