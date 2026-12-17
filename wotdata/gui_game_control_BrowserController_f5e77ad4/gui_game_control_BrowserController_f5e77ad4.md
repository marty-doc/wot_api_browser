# gui.game_control.BrowserController runtime API

- Module: gui.game_control.BrowserController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:21Z
- Symbols: 160
- Resources: 0

## Runtime symbols

### gui.game_control.BrowserController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BROWSER", 
    "BigWorld", 
    "BrowserController", 
    "BrowserEvent", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GUI_SETTINGS", 
    "IAppLoader", 
    "IBrowserController", 
    "LoadViewEvent", 
    "SFViewLoadParams", 
    "SequenceIDGenerator", 
    "SoftException", 
    "URLMacros", 
    "VIEW_ALIAS", 
    "Waiting", 
    "WebBrowser", 
    "_getGlobalFilters", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "g_eventBus", 
    "getViewName", 
    "logging", 
    "typing"
  ]
}

### gui.game_control.BrowserController.BROWSER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SIZE", 
    "VIDEO_SIZE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.BrowserController.BrowserController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_BrowserController__clearCallbacks", 
    "_BrowserController__createBrowser", 
    "_BrowserController__createDone", 
    "_BrowserController__isCreatingBrowser", 
    "_BrowserController__showBrowser", 
    "_BrowserController__stop", 
    "_BrowserController__tryCreateNextPendingBrowser", 
    "addFilterHandler", 
    "delBrowser", 
    "fini", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "nextBrowserID", 
    "onAccountBecomeNonPlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBrowserController"
  ]
}

### gui.game_control.BrowserController.BrowserController._BrowserController__clearCallbacks

- Kind: method
- Signature: (self, browserID, browser, incDelayedCreation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "browserID", 
      "browser", 
      "incDelayedCreation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserController._BrowserController__createBrowser

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserController._BrowserController__createDone

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserController._BrowserController__isCreatingBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserController._BrowserController__showBrowser

- Kind: method
- Signature: (self, browserID, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "browserID", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserController._BrowserController__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserController._BrowserController__tryCreateNextPendingBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserController.addFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserController.delBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserController.getAllBrowsers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserController.getBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserController.load

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.BrowserController.BrowserController.nextBrowserID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserController.removeFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.BrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/BrowserController.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.BrowserEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "BROWSER_CREATED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.game_control.BrowserController.EVENT_BUS_SCOPE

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

### gui.game_control.BrowserController.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.game_control.BrowserController.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.BrowserController.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.IBrowserController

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

### gui.game_control.BrowserController.IBrowserController.addFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IBrowserController", 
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

### gui.game_control.BrowserController.IBrowserController.delBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IBrowserController", 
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

### gui.game_control.BrowserController.IBrowserController.getAllBrowsers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IBrowserController", 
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

### gui.game_control.BrowserController.IBrowserController.getBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IBrowserController", 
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

### gui.game_control.BrowserController.IBrowserController.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IBrowserController", 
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

### gui.game_control.BrowserController.IBrowserController.removeFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.IBrowserController", 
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

### gui.game_control.BrowserController.LoadViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.game_control.BrowserController.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.game_control.BrowserController.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.SFViewLoadParams"
}

### gui.game_control.BrowserController.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.BrowserController.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.SequenceIDGenerator"
}

### gui.game_control.BrowserController.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.SequenceIDGenerator"
}

### gui.game_control.BrowserController.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.game_control.BrowserController.URLMacros

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.BrowserController.URLMacros._getUserMacrosName

- Kind: method
- Signature: (self, macros)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "macros"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.URLMacros._replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.URLMacros", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.BrowserController.URLMacros.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.URLMacros", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.URLMacros.hasMarcos

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.URLMacros.parse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.URLMacros", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.BrowserController.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.game_control.BrowserController.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.BrowserController.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "_WebBrowser__getBrowserKeyHandler", 
    "_WebBrowser__isValidTitle", 
    "_WebBrowser__onAudioStatusChanged", 
    "_WebBrowser__onChangeAddressBar", 
    "_WebBrowser__onConsoleMessage", 
    "_WebBrowser__onCursorUpdated", 
    "_WebBrowser__onDestroy", 
    "_WebBrowser__onJsHostQuery", 
    "_WebBrowser__onLoadEnd", 
    "_WebBrowser__onLoadStart", 
    "_WebBrowser__onLoadingStateChange", 
    "_WebBrowser__onReady", 
    "_WebBrowser__onReadyToShowContent", 
    "_WebBrowser__onResized", 
    "_WebBrowser__onTextureStateChanged", 
    "_WebBrowser__onTitleChange", 
    "addFilter", 
    "allowMiddleClick", 
    "allowMouseWheel", 
    "allowRightClick", 
    "baseUrl", 
    "browserAction", 
    "browserDown", 
    "browserFocusOut", 
    "browserMove", 
    "browserUp", 
    "changeTitle", 
    "create", 
    "cursor", 
    "destroy", 
    "executeJavascript", 
    "filterNavigation", 
    "focus", 
    "handleKeyEvent", 
    "hasBrowser", 
    "height", 
    "id", 
    "ignoreAltKey", 
    "ignoreCtrlClick", 
    "ignoreKeyEvents", 
    "ignoreShiftClick", 
    "initializationUrl", 
    "invalidateView", 
    "isAudioPlaying", 
    "isFocused", 
    "isNavigationComplete", 
    "isReady", 
    "isSuccessfulLoad", 
    "navigate", 
    "navigateBack", 
    "navigateForward", 
    "navigateStop", 
    "onBrowserHide", 
    "onBrowserShow", 
    "onResourceLoadRequest", 
    "ready", 
    "refresh", 
    "removeFilter", 
    "sendEvent", 
    "sendMessage", 
    "setAllowAutoLoadingScreen", 
    "setDisabledKeys", 
    "setIsAudioMutable", 
    "skipEscape", 
    "unfocus", 
    "updateInterval", 
    "updateSize", 
    "url", 
    "useSpecialKeys", 
    "width"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.BrowserController.WebBrowser._WebBrowser__getBrowserKeyHandler

- Kind: method
- Signature: (self, key, isKeyDown, isAltDown, isShiftDown, isCtrlDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "key", 
      "isKeyDown", 
      "isAltDown", 
      "isShiftDown", 
      "isCtrlDown"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser._WebBrowser__isValidTitle

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "title"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onAudioStatusChanged

- Kind: method
- Signature: (self, isPlaying)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPlaying"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onChangeAddressBar

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onConsoleMessage

- Kind: method
- Signature: (self, level, message, lineNumber, source, viewId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "level", 
      "message", 
      "lineNumber", 
      "source", 
      "viewId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onCursorUpdated

- Kind: method
- Signature: (self, cursor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cursor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onJsHostQuery

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onLoadEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "url", 
      "isLoaded", 
      "httpStatusCode", 
      "errorDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "", 
      ""
    ], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onLoadStart

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onLoadingStateChange

- Kind: method
- Signature: (self, isLoading)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLoading"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onReady

- Kind: method
- Signature: (self, success)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "success"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onReadyToShowContent

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onResized

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onTextureStateChanged

- Kind: method
- Signature: (self, isOk)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOk"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onTitleChange

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "title"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.addFilter

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.allowMiddleClick

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.allowMouseWheel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.allowRightClick

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.baseUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.browserAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.browserDown

- Kind: method
- Signature: (self, x, y, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "z"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.browserFocusOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.browserMove

- Kind: method
- Signature: (self, x, y, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "z"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.browserUp

- Kind: method
- Signature: (self, x, y, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "z"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.changeTitle

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "title"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.cursor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.executeJavascript

- Kind: method
- Signature: (self, script, frame)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "script", 
      "frame"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.filterNavigation

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.focus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "silent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.hasBrowser

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.height

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.ignoreAltKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.ignoreCtrlClick

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.ignoreKeyEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.ignoreShiftClick

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.initializationUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.invalidateView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.isAudioPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.isNavigationComplete

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.isSuccessfulLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.navigate

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.navigateBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.navigateForward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.navigateStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.onBrowserHide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.onBrowserShow

- Kind: method
- Signature: (self, needRefresh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "needRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.onResourceLoadRequest

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.ready

- Kind: method
- Signature: (self, success)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "success"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.refresh

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.removeFilter

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.sendEvent

- Kind: method
- Signature: (self, webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "webEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.sendMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.setAllowAutoLoadingScreen

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.setDisabledKeys

- Kind: method
- Signature: (self, keys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keys"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.setIsAudioMutable

- Kind: method
- Signature: (self, isAudioMutable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAudioMutable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.skipEscape

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.unfocus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "silent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.updateSize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.BrowserController.WebBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/WebBrowser.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.WebBrowser.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.useSpecialKeys

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController.WebBrowser.width

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

### gui.game_control.BrowserController._getGlobalFilters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/browser_filters.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController._logger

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

### gui.game_control.BrowserController.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.BrowserController.adisp_process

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

### gui.game_control.BrowserController.getViewName

- Kind: function
- Signature: (viewAlias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "viewAlias"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 359, 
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

- gui.game_control.BrowserController.BROWSER — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController._BrowserController__clearCallbacks (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController._BrowserController__createBrowser (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController._BrowserController__createDone (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController._BrowserController__isCreatingBrowser (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController._BrowserController__showBrowser (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController._BrowserController__stop (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController._BrowserController__tryCreateNextPendingBrowser (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController.addFilterHandler (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController.delBrowser (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController.fini (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController.getAllBrowsers (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController.getBrowser (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController.load (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController.nextBrowserID (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController.onDisconnected (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController.onLobbyInited (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — DECLARES_METHOD → gui.game_control.BrowserController.BrowserController.removeFilterHandler (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController — INHERITS → skeletons.gui.game_control.IBrowserController (Runtime class __bases__)
- gui.game_control.BrowserController.BrowserEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.game_control.BrowserController.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.attachCursor (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.changeSpace (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.createBattle (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.createLobby (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.detachCursor (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.fini (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.getApp (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.handleKey (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.init (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.showLobby (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — DECLARES_METHOD → gui.game_control.BrowserController.IAppLoader.syncCursor (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.BrowserController.IBrowserController — DECLARES_METHOD → gui.game_control.BrowserController.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.game_control.BrowserController.IBrowserController — DECLARES_METHOD → gui.game_control.BrowserController.IBrowserController.delBrowser (Runtime class dictionary)
- gui.game_control.BrowserController.IBrowserController — DECLARES_METHOD → gui.game_control.BrowserController.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.game_control.BrowserController.IBrowserController — DECLARES_METHOD → gui.game_control.BrowserController.IBrowserController.getBrowser (Runtime class dictionary)
- gui.game_control.BrowserController.IBrowserController — DECLARES_METHOD → gui.game_control.BrowserController.IBrowserController.load (Runtime class dictionary)
- gui.game_control.BrowserController.IBrowserController — DECLARES_METHOD → gui.game_control.BrowserController.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.game_control.BrowserController.IBrowserController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.BrowserController.LoadViewEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.game_control.BrowserController.SFViewLoadParams — DECLARES_PROPERTY → gui.game_control.BrowserController.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.game_control.BrowserController.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.game_control.BrowserController.SequenceIDGenerator — DECLARES_METHOD → gui.game_control.BrowserController.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.game_control.BrowserController.SequenceIDGenerator — DECLARES_METHOD → gui.game_control.BrowserController.SequenceIDGenerator.max (Runtime class dictionary)
- gui.game_control.BrowserController.SequenceIDGenerator — DECLARES_METHOD → gui.game_control.BrowserController.SequenceIDGenerator.next (Runtime class dictionary)
- gui.game_control.BrowserController.SequenceIDGenerator — DECLARES_PROPERTY → gui.game_control.BrowserController.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.game_control.BrowserController.SequenceIDGenerator — DECLARES_PROPERTY → gui.game_control.BrowserController.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.game_control.BrowserController.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.BrowserController.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.game_control.BrowserController.URLMacros — DECLARES_METHOD → gui.game_control.BrowserController.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.game_control.BrowserController.URLMacros — DECLARES_METHOD → gui.game_control.BrowserController.URLMacros._replace (Runtime class dictionary)
- gui.game_control.BrowserController.URLMacros — DECLARES_METHOD → gui.game_control.BrowserController.URLMacros.clear (Runtime class dictionary)
- gui.game_control.BrowserController.URLMacros — DECLARES_METHOD → gui.game_control.BrowserController.URLMacros.hasMarcos (Runtime class dictionary)
- gui.game_control.BrowserController.URLMacros — DECLARES_METHOD → gui.game_control.BrowserController.URLMacros.parse (Runtime class dictionary)
- gui.game_control.BrowserController.URLMacros — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.BrowserController.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.game_control.BrowserController.Waiting — DECLARES_METHOD → gui.game_control.BrowserController.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting — DECLARES_METHOD → gui.game_control.BrowserController.Waiting.cancelCallback (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting — DECLARES_METHOD → gui.game_control.BrowserController.Waiting.close (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting — DECLARES_METHOD → gui.game_control.BrowserController.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting — DECLARES_METHOD → gui.game_control.BrowserController.Waiting.getWaiting (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting — DECLARES_METHOD → gui.game_control.BrowserController.Waiting.getWaitingView (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting — DECLARES_METHOD → gui.game_control.BrowserController.Waiting.hide (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting — DECLARES_METHOD → gui.game_control.BrowserController.Waiting.isOpened (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting — DECLARES_METHOD → gui.game_control.BrowserController.Waiting.isResumeLocked (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting — DECLARES_METHOD → gui.game_control.BrowserController.Waiting.isSuspended (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting — DECLARES_METHOD → gui.game_control.BrowserController.Waiting.isVisible (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting — DECLARES_METHOD → gui.game_control.BrowserController.Waiting.resume (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting — DECLARES_METHOD → gui.game_control.BrowserController.Waiting.rollback (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting — DECLARES_METHOD → gui.game_control.BrowserController.Waiting.show (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting — DECLARES_METHOD → gui.game_control.BrowserController.Waiting.snapshort (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting — DECLARES_METHOD → gui.game_control.BrowserController.Waiting.suspend (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser._WebBrowser__getBrowserKeyHandler (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser._WebBrowser__isValidTitle (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser._WebBrowser__onAudioStatusChanged (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser._WebBrowser__onChangeAddressBar (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser._WebBrowser__onConsoleMessage (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser._WebBrowser__onCursorUpdated (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser._WebBrowser__onDestroy (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser._WebBrowser__onJsHostQuery (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser._WebBrowser__onLoadEnd (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser._WebBrowser__onLoadStart (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser._WebBrowser__onLoadingStateChange (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser._WebBrowser__onReady (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser._WebBrowser__onReadyToShowContent (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser._WebBrowser__onResized (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser._WebBrowser__onTextureStateChanged (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser._WebBrowser__onTitleChange (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.addFilter (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.browserAction (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.browserDown (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.browserFocusOut (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.browserMove (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.browserUp (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.changeTitle (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.create (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.destroy (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.executeJavascript (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.filterNavigation (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.focus (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.handleKeyEvent (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.invalidateView (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.navigate (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.navigateBack (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.navigateForward (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.navigateStop (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.onBrowserHide (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.onBrowserShow (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.onResourceLoadRequest (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.ready (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.refresh (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.removeFilter (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.sendEvent (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.sendMessage (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.setAllowAutoLoadingScreen (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.setDisabledKeys (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.setIsAudioMutable (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.unfocus (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_METHOD → gui.game_control.BrowserController.WebBrowser.updateSize (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.allowMiddleClick (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.allowMouseWheel (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.allowRightClick (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.baseUrl (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.cursor (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.hasBrowser (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.height (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.id (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.ignoreAltKey (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.ignoreCtrlClick (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.ignoreKeyEvents (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.ignoreShiftClick (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.initializationUrl (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.isAudioPlaying (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.isFocused (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.isNavigationComplete (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.isReady (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.isSuccessfulLoad (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.skipEscape (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.url (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.useSpecialKeys (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — DECLARES_PROPERTY → gui.game_control.BrowserController.WebBrowser.width (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.BrowserController — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.BrowserController — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.game_control.BrowserController — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.BrowserController — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.BrowserController — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.BrowserController — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.BrowserController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:21Z | runtime_introspection | Read-only REPL inventory: 160 symbols and 160 relationships.
