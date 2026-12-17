# skeletons.gui.app_loader runtime API

- Module: skeletons.gui.app_loader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:22Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### skeletons.gui.app_loader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ApplicationStateID", 
    "Event", 
    "GuiGlobalSpaceID", 
    "IAppFactory", 
    "IAppLoader", 
    "IGlobalSpace", 
    "IWaitingWidget", 
    "IWaitingWorker", 
    "absolute_import", 
    "typing"
  ]
}

### skeletons.gui.app_loader.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### skeletons.gui.app_loader.ApplicationStateID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "INITIALIZED", 
    "INITIALIZING", 
    "NOT_CREATED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.app_loader.Event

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

### skeletons.gui.app_loader.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.Event", 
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

### skeletons.gui.app_loader.GuiGlobalSpaceID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.app_loader.IAppFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "attachCursor", 
    "createBattle", 
    "createLobby", 
    "destroy", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "getApp", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getWaitingWorker", 
    "goToBattleLoading", 
    "goToBattlePage", 
    "goToLobby", 
    "goToLogin", 
    "handleKey", 
    "hasApp", 
    "hideBattle", 
    "hideLobby", 
    "loadBattlePage", 
    "reloadLobbyPackages", 
    "showBattle", 
    "showLobby", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.app_loader.IAppFactory.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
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
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.createBattle

- Kind: method
- Signature: (self, arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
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
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.goToBattleLoading

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.goToBattlePage

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.goToLobby

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.goToLogin

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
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
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.hasApp

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.hideBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.hideLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.loadBattlePage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.reloadLobbyPackages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.showBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppFactory.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppFactory", 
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
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IAppLoader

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

### skeletons.gui.app_loader.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IAppLoader", 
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

### skeletons.gui.app_loader.IGlobalSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "fini", 
    "getSpaceID", 
    "hideGUI", 
    "init", 
    "setup", 
    "showGUI", 
    "update", 
    "updateGUI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.app_loader.IGlobalSpace.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IGlobalSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IGlobalSpace.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IGlobalSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IGlobalSpace.hideGUI

- Kind: method
- Signature: (self, appFactory, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IGlobalSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appFactory", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IGlobalSpace.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IGlobalSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IGlobalSpace.setup

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IGlobalSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### skeletons.gui.app_loader.IGlobalSpace.showGUI

- Kind: method
- Signature: (self, appFactory, appNS, appState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IGlobalSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "appFactory", 
      "appNS", 
      "appState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IGlobalSpace.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IGlobalSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IGlobalSpace.updateGUI

- Kind: method
- Signature: (self, appFactory, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IGlobalSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appFactory", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWidget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "cancelCallback", 
    "hideWaiting", 
    "setBackgroundImage", 
    "setCallback", 
    "showWaiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.app_loader.IWaitingWidget.cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWidget.hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWidget.setBackgroundImage

- Kind: method
- Signature: (self, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "image"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWidget.setCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWidget", 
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
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWidget.showWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWidget", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "messageID", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWorker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "cancelCallback", 
    "close", 
    "getSuspendedWaitingTask", 
    "getWaitingTask", 
    "getWaitingView", 
    "hide", 
    "isResumeLocked", 
    "isSuspended", 
    "isWaitingShown", 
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

### skeletons.gui.app_loader.IWaitingWorker.cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWorker.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWorker.getSuspendedWaitingTask

- Kind: method
- Signature: (self, messageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "messageID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWorker.getWaitingTask

- Kind: method
- Signature: (self, messageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "messageID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWorker.getWaitingView

- Kind: method
- Signature: (self, isBlocking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBlocking"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWorker.hide

- Kind: method
- Signature: (self, messageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "messageID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWorker.isResumeLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWorker.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWorker.isWaitingShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "messageID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWorker.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWorker.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWorker.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "messageID", 
      "isSingle", 
      "interruptCallback", 
      "isBlocking", 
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
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWorker.snapshort

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.app_loader.IWaitingWorker.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.app_loader.IWaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 122, 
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

- skeletons.gui.app_loader.ApplicationStateID — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.app_loader.Event — DECLARES_METHOD → skeletons.gui.app_loader.Event.clear (Runtime class dictionary)
- skeletons.gui.app_loader.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- skeletons.gui.app_loader.GuiGlobalSpaceID — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.attachCursor (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.createBattle (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.createLobby (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.destroy (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.destroyBattle (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.destroyLobby (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.detachCursor (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.getApp (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.getDefBattleApp (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.getDefLobbyApp (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.getWaitingWorker (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.goToBattleLoading (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.goToBattlePage (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.goToLobby (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.goToLogin (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.handleKey (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.hasApp (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.hideBattle (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.hideLobby (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.loadBattlePage (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.reloadLobbyPackages (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.showBattle (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.showLobby (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — DECLARES_METHOD → skeletons.gui.app_loader.IAppFactory.syncCursor (Runtime class dictionary)
- skeletons.gui.app_loader.IAppFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.attachCursor (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.changeSpace (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.createBattle (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.createLobby (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.destroyBattle (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.destroyLobby (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.detachCursor (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.fini (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.getApp (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.getAppStateID (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.getDefBattleApp (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.getSpaceID (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.getWaitingWorker (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.handleKey (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.init (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.showLobby (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.switchAccountEntity (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — DECLARES_METHOD → skeletons.gui.app_loader.IAppLoader.syncCursor (Runtime class dictionary)
- skeletons.gui.app_loader.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.app_loader.IGlobalSpace — DECLARES_METHOD → skeletons.gui.app_loader.IGlobalSpace.fini (Runtime class dictionary)
- skeletons.gui.app_loader.IGlobalSpace — DECLARES_METHOD → skeletons.gui.app_loader.IGlobalSpace.getSpaceID (Runtime class dictionary)
- skeletons.gui.app_loader.IGlobalSpace — DECLARES_METHOD → skeletons.gui.app_loader.IGlobalSpace.hideGUI (Runtime class dictionary)
- skeletons.gui.app_loader.IGlobalSpace — DECLARES_METHOD → skeletons.gui.app_loader.IGlobalSpace.init (Runtime class dictionary)
- skeletons.gui.app_loader.IGlobalSpace — DECLARES_METHOD → skeletons.gui.app_loader.IGlobalSpace.setup (Runtime class dictionary)
- skeletons.gui.app_loader.IGlobalSpace — DECLARES_METHOD → skeletons.gui.app_loader.IGlobalSpace.showGUI (Runtime class dictionary)
- skeletons.gui.app_loader.IGlobalSpace — DECLARES_METHOD → skeletons.gui.app_loader.IGlobalSpace.update (Runtime class dictionary)
- skeletons.gui.app_loader.IGlobalSpace — DECLARES_METHOD → skeletons.gui.app_loader.IGlobalSpace.updateGUI (Runtime class dictionary)
- skeletons.gui.app_loader.IGlobalSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.app_loader.IWaitingWidget — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWidget.cancelCallback (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWidget — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWidget.hideWaiting (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWidget — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWidget.setBackgroundImage (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWidget — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWidget.setCallback (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWidget — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWidget.showWaiting (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWidget — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.app_loader.IWaitingWorker — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWorker.cancelCallback (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWorker.close (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWorker.getSuspendedWaitingTask (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWorker.getWaitingTask (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWorker.getWaitingView (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWorker.hide (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWorker.isResumeLocked (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWorker.isSuspended (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWorker.isWaitingShown (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWorker.resume (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWorker.rollback (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWorker.show (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWorker.snapshort (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker — DECLARES_METHOD → skeletons.gui.app_loader.IWaitingWorker.suspend (Runtime class dictionary)
- skeletons.gui.app_loader.IWaitingWorker — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.app_loader — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:22Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 80 relationships.
