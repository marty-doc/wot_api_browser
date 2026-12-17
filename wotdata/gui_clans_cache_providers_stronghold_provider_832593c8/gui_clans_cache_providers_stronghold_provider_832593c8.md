# gui.clans.cache_providers.stronghold_provider runtime API

- Module: gui.clans.cache_providers.stronghold_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:41Z
- Symbols: 77
- Resources: 0

## Runtime symbols

### gui.clans.cache_providers.stronghold_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ClientStrongholdProvider", 
    "DialogsInterface", 
    "EVENT_BUS_SCOPE", 
    "FUNCTIONAL_FLAG", 
    "IBaseProvider", 
    "IBrowserController", 
    "IGlobalListener", 
    "ILobbyContext", 
    "LeavePrbAction", 
    "OpenInternalBrowser", 
    "ShowInBrowserItem", 
    "_logger", 
    "adisp_process", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "isStrongholdsEnabled", 
    "logging"
  ]
}

### gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ClientStrongholdProvider__checkSwitch", 
    "_ClientStrongholdProvider__leave", 
    "_ClientStrongholdProvider__onServerSettingChanged", 
    "_ClientStrongholdProvider__onStrogholdLoaded", 
    "_ClientStrongholdProvider__onStrongholdsActivate", 
    "_ClientStrongholdProvider__onStrongholdsDeactivate", 
    "_ClientStrongholdProvider__showPopupDlg", 
    "browserCtrl", 
    "isTabActive", 
    "loadUrl", 
    "lobbyContext", 
    "onPrbEntitySwitched", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.clans.cache_providers.base_provider.IBaseProvider", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider._ClientStrongholdProvider__checkSwitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/stronghold_provider.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider._ClientStrongholdProvider__leave

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider._ClientStrongholdProvider__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/stronghold_provider.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider._ClientStrongholdProvider__onStrogholdLoaded

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/stronghold_provider.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider._ClientStrongholdProvider__onStrongholdsActivate

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/stronghold_provider.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider._ClientStrongholdProvider__onStrongholdsDeactivate

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/stronghold_provider.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider._ClientStrongholdProvider__showPopupDlg

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider.isTabActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/stronghold_provider.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider.loadUrl

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/stronghold_provider.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/stronghold_provider.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/stronghold_provider.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withClear"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/clans/cache_providers/stronghold_provider.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.cache_providers.stronghold_provider.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.clans.cache_providers.stronghold_provider.IBaseProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.cache_providers.stronghold_provider.IBaseProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.IBaseProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/cache_providers/base_provider.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.IBaseProvider.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.IBaseProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withClear"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/clans/cache_providers/base_provider.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.IBrowserController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "addFilterHandler", 
    "delBrowser", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "onBrowserAdded", 
    "onBrowserDeleted", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.clans.cache_providers.stronghold_provider.IBrowserController.addFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.IBrowserController.delBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.IBrowserController.getAllBrowsers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.IBrowserController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.IBrowserController.getBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.IBrowserController.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.IBrowserController", 
  "signature_details": {
    "arg_count": 17, 
    "argument_names": [
      "self", 
      "url", 
      "title", 
      "showActionBtn", 
      "showWaiting", 
      "browserID", 
      "isAsync", 
      "browserSize", 
      "isDefault", 
      "callback", 
      "showCloseBtn", 
      "useBrowserWindow", 
      "isModal", 
      "showCreateWaiting", 
      "handlers", 
      "showBrowserCallback", 
      "isSolidBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True", 
      "True", 
      "", 
      "False", 
      "", 
      "True", 
      "", 
      "False", 
      "True", 
      "False", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.IBrowserController.removeFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.clans.cache_providers.stronghold_provider.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.ILobbyContext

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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext"
}

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext"
}

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ILobbyContext", 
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

### gui.clans.cache_providers.stronghold_provider.LeavePrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ignoreConfirmation", 
    "isExit", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.cache_providers.stronghold_provider.OpenInternalBrowser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_browserID", 
    "_doInvoke", 
    "_getHandlers", 
    "_isSolidBorder", 
    "_showRefresh", 
    "_size", 
    "_webHandlerName", 
    "browserCtrl", 
    "invoke"
  ], 
  "bases": [
    "gui.wgnc.actions._OpenBrowser", 
    "gui.wgnc.common.WebHandlersContainer"
  ]
}

### gui.clans.cache_providers.stronghold_provider.OpenInternalBrowser._doInvoke

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.OpenInternalBrowser", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.cache_providers.stronghold_provider.OpenInternalBrowser._getHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.OpenInternalBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/actions.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.OpenInternalBrowser.invoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.OpenInternalBrowser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "actor"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgnc/actions.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.ShowInBrowserItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ShowInBrowserItem__getTitle", 
    "browserCtrl", 
    "getType", 
    "show"
  ], 
  "bases": [
    "gui.wgnc.proxy_data._ProxyDataItem", 
    "gui.wgnc.common.WebHandlersContainer"
  ]
}

### gui.clans.cache_providers.stronghold_provider.ShowInBrowserItem._ShowInBrowserItem__getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ShowInBrowserItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.ShowInBrowserItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ShowInBrowserItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/proxy_data.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.ShowInBrowserItem.show

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.stronghold_provider.ShowInBrowserItem", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.cache_providers.stronghold_provider._logger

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

### gui.clans.cache_providers.stronghold_provider.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.cache_providers.stronghold_provider.isStrongholdsEnabled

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

- gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider._ClientStrongholdProvider__checkSwitch (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider._ClientStrongholdProvider__leave (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider._ClientStrongholdProvider__onServerSettingChanged (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider._ClientStrongholdProvider__onStrogholdLoaded (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider._ClientStrongholdProvider__onStrongholdsActivate (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider._ClientStrongholdProvider__onStrongholdsDeactivate (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider._ClientStrongholdProvider__showPopupDlg (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider.isTabActive (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider.loadUrl (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider.onPrbEntitySwitched (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider.stop (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider — INHERITS → gui.clans.cache_providers.base_provider.IBaseProvider (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider.ClientStrongholdProvider — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider.IBaseProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.IBaseProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.IBaseProvider — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.IBaseProvider.stop (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.IBaseProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider.IBrowserController — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.IBrowserController — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.IBrowserController.delBrowser (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.IBrowserController — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.IBrowserController — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.IBrowserController.getBrowser (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.IBrowserController — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.IBrowserController.load (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.IBrowserController — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.IBrowserController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider.IGlobalListener — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.IGlobalListener — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.IGlobalListener — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.IGlobalListener — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.clear (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.update (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_PROPERTY → gui.clans.cache_providers.stronghold_provider.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — DECLARES_PROPERTY → gui.clans.cache_providers.stronghold_provider.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_provider.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider.LeavePrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider.OpenInternalBrowser — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.OpenInternalBrowser._doInvoke (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.OpenInternalBrowser — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.OpenInternalBrowser._getHandlers (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.OpenInternalBrowser — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.OpenInternalBrowser.invoke (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.OpenInternalBrowser — INHERITS → gui.wgnc.actions._OpenBrowser (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider.OpenInternalBrowser — INHERITS → gui.wgnc.common.WebHandlersContainer (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider.ShowInBrowserItem — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ShowInBrowserItem._ShowInBrowserItem__getTitle (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ShowInBrowserItem — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ShowInBrowserItem.getType (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ShowInBrowserItem — DECLARES_METHOD → gui.clans.cache_providers.stronghold_provider.ShowInBrowserItem.show (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_provider.ShowInBrowserItem — INHERITS → gui.wgnc.common.WebHandlersContainer (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider.ShowInBrowserItem — INHERITS → gui.wgnc.proxy_data._ProxyDataItem (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_provider — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.clans.cache_providers.stronghold_provider — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.clans.cache_providers.stronghold_provider — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.clans.cache_providers.stronghold_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.clans.cache_providers.stronghold_provider — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:41Z | runtime_introspection | Read-only REPL inventory: 77 symbols and 85 relationships.
