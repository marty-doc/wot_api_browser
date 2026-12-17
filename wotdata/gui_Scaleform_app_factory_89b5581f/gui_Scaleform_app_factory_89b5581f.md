# gui.Scaleform.app_factory runtime API

- Module: gui.Scaleform.app_factory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:27Z
- Symbols: 190
- Resources: 0

## Runtime symbols

### gui.Scaleform.app_factory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "AS3_AppFactory", 
    "AlwaysValidObject", 
    "BATTLE_SHARED_LAYOUTS_CONFIG", 
    "BattleEntry", 
    "BattleReplay", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "EmptyAppFactory", 
    "GUI_SETTINGS", 
    "IAppFactory", 
    "IGuiLoader", 
    "LobbyEntry", 
    "PackageImporter", 
    "RANDOM_BATTLE_PAGE_CONFIG", 
    "SFViewLoadParams", 
    "VIEW_ALIAS", 
    "VIEW_BATTLE_PAGE_CONFIG_BY_ARENA_GUI_TYPE", 
    "WaitingWorker", 
    "WindowFlags", 
    "_CTRL_FLAG", 
    "_SPACE", 
    "_logger", 
    "absolute_import", 
    "app_settings", 
    "collectScaleformBattlePackages", 
    "collectScaleformLobbyPackages", 
    "createAppFactory", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_overrideScaleFormViewsConfig", 
    "g_windowsStoredData", 
    "logging", 
    "sf_config", 
    "typing", 
    "viewitems", 
    "weakref"
  ]
}

### gui.Scaleform.app_factory.ARENA_GUI_TYPE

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

### gui.Scaleform.app_factory.AS3_AppFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_AS3_AppFactory__apps", 
    "_AS3_AppFactory__closeApp", 
    "_AS3_AppFactory__ctrlModeFlags", 
    "_AS3_AppFactory__gui", 
    "_AS3_AppFactory__importer", 
    "_AS3_AppFactory__packages", 
    "_AS3_AppFactory__waiting", 
    "_loadBattlePage", 
    "_setActive", 
    "_toggleBattleLoading", 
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
    "getMainWindow", 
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
    "skeletons.gui.app_loader.IAppFactory"
  ]
}

### gui.Scaleform.app_factory.AS3_AppFactory._AS3_AppFactory__closeApp

- Kind: method
- Signature: (self, appNS, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory._loadBattlePage

- Kind: method
- Signature: (self, arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory._setActive

- Kind: method
- Signature: (self, appNS, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory._toggleBattleLoading

- Kind: method
- Signature: (toggle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toggle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "3"
    ], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.createBattle

- Kind: method
- Signature: (self, arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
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
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.getMainWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.goToBattleLoading

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.goToBattlePage

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.goToLobby

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.goToLogin

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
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
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.hasApp

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.hideBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.hideLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.loadBattlePage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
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
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.reloadLobbyPackages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.showBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AS3_AppFactory.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AS3_AppFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "3"
    ], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AlwaysValidObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeName", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.app_factory.AlwaysValidObject._makeName

- Kind: method
- Signature: (cls, parentName, nodeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AlwaysValidObject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "parentName", 
      "nodeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.AlwaysValidObject.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.AlwaysValidObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_BattleEntry__getCursorFromContainer", 
    "_createColorSchemeManager", 
    "_createContainerManager", 
    "_createContextMenuManager", 
    "_createCursorManager", 
    "_createGlobalVarsManager", 
    "_createGraphicsOptimizationManager", 
    "_createImageManager", 
    "_createLoaderManager", 
    "_createPopoverManager", 
    "_createSoundManager", 
    "_createToolTipManager", 
    "_createTutorialManager", 
    "_createTweenManager", 
    "_createUILoggerManager", 
    "_createUtilsManager", 
    "_createVoiceChatManager", 
    "_getRequiredLibraries", 
    "_loadWaiting", 
    "_setup", 
    "afterCreate", 
    "beforeDelete", 
    "enterGuiControlMode", 
    "handleKey", 
    "hasGuiControlModeConsumers", 
    "leaveGuiControlMode", 
    "registerGuiKeyHandler", 
    "unregisterGuiKeyHandler"
  ], 
  "bases": [
    "gui.Scaleform.framework.application.AppEntry"
  ]
}

### gui.Scaleform.app_factory.BattleEntry._BattleEntry__getCursorFromContainer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._createColorSchemeManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._createContainerManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._createContextMenuManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._createCursorManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._createGlobalVarsManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._createGraphicsOptimizationManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._createImageManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._createLoaderManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._createPopoverManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._createSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._createToolTipManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._createTutorialManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._createTweenManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._createUILoggerManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._createUtilsManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._createVoiceChatManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._getRequiredLibraries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._loadWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry._setup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry.afterCreate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.app_factory.BattleEntry.beforeDelete

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.app_factory.BattleEntry.enterGuiControlMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "consumerID", 
      "cursorVisible", 
      "enableAiming", 
      "stopVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry.hasGuiControlModeConsumers

- Kind: method
- Signature: (self, *consumersIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry.leaveGuiControlMode

- Kind: method
- Signature: (self, consumerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry.registerGuiKeyHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.BattleEntry.unregisterGuiKeyHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.BattleEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/battle_entry.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.EVENT_BUS_SCOPE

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

### gui.Scaleform.app_factory.EmptyAppFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "getWaitingWorker", 
    "reloadLobbyPackages"
  ], 
  "bases": [
    "shared_utils.AlwaysValidObject", 
    "skeletons.gui.app_loader.IAppFactory"
  ]
}

### gui.Scaleform.app_factory.EmptyAppFactory.createBattle

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.EmptyAppFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.EmptyAppFactory.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.EmptyAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.EmptyAppFactory.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.EmptyAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.EmptyAppFactory.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.EmptyAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.EmptyAppFactory.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.EmptyAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.EmptyAppFactory.reloadLobbyPackages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.EmptyAppFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.GUI_SETTINGS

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

### gui.Scaleform.app_factory.IAppFactory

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

### gui.Scaleform.app_factory.IAppFactory.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.createBattle

- Kind: method
- Signature: (self, arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.goToBattleLoading

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.goToBattlePage

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.goToLobby

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.goToLogin

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.hasApp

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.hideBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.hideLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.loadBattlePage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.reloadLobbyPackages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.showBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IAppFactory.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IAppFactory", 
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

### gui.Scaleform.app_factory.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.app_factory.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

### gui.Scaleform.app_factory.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

### gui.Scaleform.app_factory.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

### gui.Scaleform.app_factory.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

### gui.Scaleform.app_factory.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

### gui.Scaleform.app_factory.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

### gui.Scaleform.app_factory.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

### gui.Scaleform.app_factory.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

### gui.Scaleform.app_factory.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.IGuiLoader"
}

### gui.Scaleform.app_factory.LobbyEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_LobbyEntry__finiLSM", 
    "_LobbyEntry__getWaitingFromContainer", 
    "_LobbyEntry__initLSM", 
    "_createCacheManager", 
    "_createColorSchemeManager", 
    "_createContainerManager", 
    "_createContextMenuManager", 
    "_createCursorManager", 
    "_createEventLogMgr", 
    "_createGameInputManager", 
    "_createGlobalVarsManager", 
    "_createGraphicsOptimizationManager", 
    "_createImageManager", 
    "_createLoaderManager", 
    "_createPopoverManager", 
    "_createSoundManager", 
    "_createToolTipManager", 
    "_createTutorialManager", 
    "_createTweenManager", 
    "_createUILoggerManager", 
    "_createUtilsManager", 
    "_createVoiceChatManager", 
    "_getRequiredLibraries", 
    "_loadWaiting", 
    "_setup", 
    "afterCreate", 
    "beforeDelete", 
    "loadView", 
    "stateMachine", 
    "waitingManager"
  ], 
  "bases": [
    "gui.Scaleform.framework.application.AppEntry"
  ]
}

### gui.Scaleform.app_factory.LobbyEntry._LobbyEntry__finiLSM

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._LobbyEntry__getWaitingFromContainer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._LobbyEntry__initLSM

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createCacheManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createColorSchemeManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createContainerManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createContextMenuManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createCursorManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createEventLogMgr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createGameInputManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createGlobalVarsManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createGraphicsOptimizationManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createImageManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createLoaderManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createPopoverManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createToolTipManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createTutorialManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createTweenManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createUILoggerManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createUtilsManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._createVoiceChatManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._getRequiredLibraries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._loadWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry._setup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.LobbyEntry.afterCreate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.app_factory.LobbyEntry.beforeDelete

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.app_factory.LobbyEntry.loadView

- Kind: method
- Signature: (self, loadParams, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadParams"
    ], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.app_factory.LobbyEntry.stateMachine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

### gui.Scaleform.app_factory.LobbyEntry.waitingManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.LobbyEntry"
}

### gui.Scaleform.app_factory.PackageImporter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_PackageImporter__guiLoader", 
    "_aliases", 
    "_contextMenuTypes", 
    "_getHandlesWithoutExtensionOverride", 
    "_handlers", 
    "_loadPackage", 
    "_stateMachineConfigurators", 
    "getAliasesByPackage", 
    "getLoadedPackages", 
    "isPackageLoaded", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.app_factory.PackageImporter._getHandlesWithoutExtensionOverride

- Kind: method
- Signature: (self, handlers, arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.PackageImporter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "handlers", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.PackageImporter._loadPackage

- Kind: method
- Signature: (self, path, arenaGuiType, isExtention)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.PackageImporter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "path", 
      "arenaGuiType", 
      "isExtention"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.PackageImporter.getAliasesByPackage

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.PackageImporter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.PackageImporter.getLoadedPackages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.PackageImporter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.PackageImporter.isPackageLoaded

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.PackageImporter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.PackageImporter.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.PackageImporter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "app", 
      "seq", 
      "arenaGuiType", 
      "isExtention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.PackageImporter.unload

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.PackageImporter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seq"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.SFViewLoadParams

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

### gui.Scaleform.app_factory.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.app_factory.SFViewLoadParams"
}

### gui.Scaleform.app_factory.VIEW_ALIAS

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

### gui.Scaleform.app_factory.WaitingWorker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_WaitingWorker__appFactory", 
    "_WaitingWorker__blocking", 
    "_WaitingWorker__closeTransitionInLobby", 
    "_WaitingWorker__isShown", 
    "_WaitingWorker__nonBlocking", 
    "_WaitingWorker__onAppDestroyed", 
    "_WaitingWorker__onAppInitialized", 
    "_WaitingWorker__onBlockingWaitingDisposed", 
    "_WaitingWorker__onNonBlockingWaitingDisposed", 
    "_WaitingWorker__onViewLoaded", 
    "_WaitingWorker__resumeLockers", 
    "_WaitingWorker__suspendStack", 
    "_WaitingWorker__swtichTransitionToTriggerMode", 
    "_WaitingWorker__transition", 
    "_WaitingWorker__transitionMessageID", 
    "_WaitingWorker__waitingStack", 
    "_hasAlwaysOnTopWaiting", 
    "_hasBlockingWaiting", 
    "_hideWaiting", 
    "_insertToStack", 
    "_showWaiting", 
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
    "start", 
    "stop", 
    "suspend"
  ], 
  "bases": [
    "skeletons.gui.app_loader.IWaitingWorker"
  ]
}

### gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__closeTransitionInLobby

- Kind: method
- Signature: (self, nonBlocking, blocking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nonBlocking", 
      "blocking"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onAppDestroyed

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onAppInitialized

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onBlockingWaitingDisposed

- Kind: method
- Signature: (self, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onNonBlockingWaitingDisposed

- Kind: method
- Signature: (self, pyEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onViewLoaded

- Kind: method
- Signature: (self, pyView, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pyView", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__swtichTransitionToTriggerMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker._hasAlwaysOnTopWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker._hasBlockingWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker._hideWaiting

- Kind: method
- Signature: (self, task)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "task"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker._insertToStack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "message", 
      "interruptCallback", 
      "isBlocking", 
      "isAlwaysOnTop", 
      "insertBeforeTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker._showWaiting

- Kind: method
- Signature: (self, task)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "task"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker.cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker.getSuspendedWaitingTask

- Kind: method
- Signature: (self, messageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "messageID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker.getWaitingTask

- Kind: method
- Signature: (self, messageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "messageID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker.getWaitingView

- Kind: method
- Signature: (self, isBlocking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBlocking"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker.hide

- Kind: method
- Signature: (self, messageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "messageID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker.isResumeLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker.isWaitingShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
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
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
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
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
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
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker.snapshort

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker.start

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WaitingWorker.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.app_factory.WaitingWorker", 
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
    "filename": "scripts/client/gui/Scaleform/waiting_worker.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.app_factory._CTRL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AIMING_ENABLED", 
    "CURSOR_ATTACHED", 
    "CURSOR_DETACHED", 
    "CURSOR_VISIBLE", 
    "GUI_ENABLED", 
    "MOVING_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.app_factory._SPACE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.app_factory._logger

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

### gui.Scaleform.app_factory.collectScaleformBattlePackages

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "guiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.collectScaleformLobbyPackages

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
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.createAppFactory

- Kind: function
- Signature: (forceEmptyFactory=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "forceEmptyFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/app_factory.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.app_factory.g_windowsStoredData

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_WindowsStoredDataManager__targetMask", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_WindowsStoredDataManager__isStarted", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_WindowsStoredDataManager__storedData", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_WindowsStoredDataManager__supported", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_WindowsStoredDataManager__trustedCriteria", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_WindowsStoredDataManager__loader", 
      "type": "gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader"
    }
  ], 
  "class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### gui.Scaleform.app_factory.viewitems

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

- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory._AS3_AppFactory__closeApp (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory._loadBattlePage (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory._setActive (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory._toggleBattleLoading (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.attachCursor (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.createBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.createLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.destroy (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.destroyBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.destroyLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.detachCursor (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.getApp (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.getMainWindow (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.goToBattleLoading (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.goToBattlePage (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.goToLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.goToLogin (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.handleKey (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.hasApp (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.hideBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.hideLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.loadBattlePage (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.reloadLobbyPackages (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.showBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.showLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.AS3_AppFactory.syncCursor (Runtime class dictionary)
- gui.Scaleform.app_factory.AS3_AppFactory — INHERITS → skeletons.gui.app_loader.IAppFactory (Runtime class __bases__)
- gui.Scaleform.app_factory.AlwaysValidObject — DECLARES_METHOD → gui.Scaleform.app_factory.AlwaysValidObject._makeName (Runtime class dictionary)
- gui.Scaleform.app_factory.AlwaysValidObject — DECLARES_METHOD → gui.Scaleform.app_factory.AlwaysValidObject.getName (Runtime class dictionary)
- gui.Scaleform.app_factory.AlwaysValidObject — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._BattleEntry__getCursorFromContainer (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._createColorSchemeManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._createContainerManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._createContextMenuManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._createCursorManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._createGlobalVarsManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._createGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._createImageManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._createLoaderManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._createPopoverManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._createSoundManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._createToolTipManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._createTutorialManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._createTweenManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._createUILoggerManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._createUtilsManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._createVoiceChatManager (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._getRequiredLibraries (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._loadWaiting (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry._setup (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry.afterCreate (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry.beforeDelete (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry.enterGuiControlMode (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry.handleKey (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry.hasGuiControlModeConsumers (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry.leaveGuiControlMode (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry.registerGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — DECLARES_METHOD → gui.Scaleform.app_factory.BattleEntry.unregisterGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.app_factory.BattleEntry — INHERITS → gui.Scaleform.framework.application.AppEntry (Runtime class __bases__)
- gui.Scaleform.app_factory.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.app_factory.EmptyAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.EmptyAppFactory.createBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.EmptyAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.EmptyAppFactory.createLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.EmptyAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.EmptyAppFactory.destroyBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.EmptyAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.EmptyAppFactory.destroyLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.EmptyAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.EmptyAppFactory.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.app_factory.EmptyAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.EmptyAppFactory.reloadLobbyPackages (Runtime class dictionary)
- gui.Scaleform.app_factory.EmptyAppFactory — INHERITS → shared_utils.AlwaysValidObject (Runtime class __bases__)
- gui.Scaleform.app_factory.EmptyAppFactory — INHERITS → skeletons.gui.app_loader.IAppFactory (Runtime class __bases__)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.attachCursor (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.createBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.createLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.destroy (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.destroyBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.destroyLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.detachCursor (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.getApp (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.goToBattleLoading (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.goToBattlePage (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.goToLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.goToLogin (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.handleKey (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.hasApp (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.hideBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.hideLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.loadBattlePage (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.reloadLobbyPackages (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.showBattle (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.showLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — DECLARES_METHOD → gui.Scaleform.app_factory.IAppFactory.syncCursor (Runtime class dictionary)
- gui.Scaleform.app_factory.IAppFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.app_factory.IGuiLoader — DECLARES_METHOD → gui.Scaleform.app_factory.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.app_factory.IGuiLoader — DECLARES_METHOD → gui.Scaleform.app_factory.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.app_factory.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.app_factory.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.app_factory.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.app_factory.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.app_factory.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.app_factory.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.app_factory.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.app_factory.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.app_factory.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.app_factory.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.app_factory.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._LobbyEntry__finiLSM (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._LobbyEntry__getWaitingFromContainer (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._LobbyEntry__initLSM (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createCacheManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createColorSchemeManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createContainerManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createContextMenuManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createCursorManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createEventLogMgr (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createGameInputManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createGlobalVarsManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createImageManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createLoaderManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createPopoverManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createSoundManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createToolTipManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createTutorialManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createTweenManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createUILoggerManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createUtilsManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._createVoiceChatManager (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._getRequiredLibraries (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._loadWaiting (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry._setup (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry.afterCreate (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry.beforeDelete (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_METHOD → gui.Scaleform.app_factory.LobbyEntry.loadView (Runtime class dictionary)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_PROPERTY → gui.Scaleform.app_factory.LobbyEntry.stateMachine (Runtime property descriptor)
- gui.Scaleform.app_factory.LobbyEntry — DECLARES_PROPERTY → gui.Scaleform.app_factory.LobbyEntry.waitingManager (Runtime property descriptor)
- gui.Scaleform.app_factory.LobbyEntry — INHERITS → gui.Scaleform.framework.application.AppEntry (Runtime class __bases__)
- gui.Scaleform.app_factory.PackageImporter — DECLARES_METHOD → gui.Scaleform.app_factory.PackageImporter._getHandlesWithoutExtensionOverride (Runtime class dictionary)
- gui.Scaleform.app_factory.PackageImporter — DECLARES_METHOD → gui.Scaleform.app_factory.PackageImporter._loadPackage (Runtime class dictionary)
- gui.Scaleform.app_factory.PackageImporter — DECLARES_METHOD → gui.Scaleform.app_factory.PackageImporter.getAliasesByPackage (Runtime class dictionary)
- gui.Scaleform.app_factory.PackageImporter — DECLARES_METHOD → gui.Scaleform.app_factory.PackageImporter.getLoadedPackages (Runtime class dictionary)
- gui.Scaleform.app_factory.PackageImporter — DECLARES_METHOD → gui.Scaleform.app_factory.PackageImporter.isPackageLoaded (Runtime class dictionary)
- gui.Scaleform.app_factory.PackageImporter — DECLARES_METHOD → gui.Scaleform.app_factory.PackageImporter.load (Runtime class dictionary)
- gui.Scaleform.app_factory.PackageImporter — DECLARES_METHOD → gui.Scaleform.app_factory.PackageImporter.unload (Runtime class dictionary)
- gui.Scaleform.app_factory.PackageImporter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.app_factory.SFViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.app_factory.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.app_factory.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.app_factory.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__closeTransitionInLobby (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onAppDestroyed (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onAppInitialized (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onBlockingWaitingDisposed (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onNonBlockingWaitingDisposed (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker._WaitingWorker__swtichTransitionToTriggerMode (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker._hasAlwaysOnTopWaiting (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker._hasBlockingWaiting (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker._hideWaiting (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker._insertToStack (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker._showWaiting (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker.cancelCallback (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker.close (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker.getSuspendedWaitingTask (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker.getWaitingTask (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker.getWaitingView (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker.hide (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker.isResumeLocked (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker.isSuspended (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker.isWaitingShown (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker.resume (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker.rollback (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker.show (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker.snapshort (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker.start (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker.stop (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — DECLARES_METHOD → gui.Scaleform.app_factory.WaitingWorker.suspend (Runtime class dictionary)
- gui.Scaleform.app_factory.WaitingWorker — INHERITS → skeletons.gui.app_loader.IWaitingWorker (Runtime class __bases__)
- gui.Scaleform.app_factory.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.app_factory._CTRL_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.app_factory._SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.app_factory — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.app_factory — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.app_factory — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager (Instance found in module global namespace)
- gui.Scaleform.app_factory — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.Scaleform.app_factory — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.app_factory — IMPORTS → gui.Scaleform.daapi.settings.config (Runtime module namespace reference)
- gui.Scaleform.app_factory — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)
- gui.Scaleform.app_factory — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.app_factory — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.app_factory — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.app_factory — IMPORTS → typing (Runtime module namespace reference)
- gui.Scaleform.app_factory — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:27Z | runtime_introspection | Read-only REPL inventory: 190 symbols and 194 relationships.
