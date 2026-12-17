# open_bundle.gui.game_control.open_bundle_controller runtime API

- Module: open_bundle.gui.game_control.open_bundle_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:54Z
- Symbols: 127
- Resources: 0

## Runtime symbols

### open_bundle.gui.game_control.open_bundle_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BonusLayoutConfig", 
    "BundlesConfig", 
    "Event", 
    "EventManager", 
    "EventsHandler", 
    "ILobbyContext", 
    "IOpenBundleController", 
    "ONE_DAY", 
    "OPEN_BUNDLE_GAME_PARAMS_KEY", 
    "OPEN_BUNDLE_PDATA_KEY", 
    "OpenBundleController", 
    "OpenBundleSyncData", 
    "RARE_TAG", 
    "SimpleNotifier", 
    "SwitchHangarHelper", 
    "UNIC_NOTIFICATION_TAG", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "getServerUTCTime", 
    "logging", 
    "parseBonusData", 
    "partial", 
    "serverSettingsChangeListener"
  ]
}

### open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BonusLayoutConfig__getParameter", 
    "_BonusLayoutConfig__loadLayout", 
    "clear", 
    "getIsVisible", 
    "getPriority", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig._BonusLayoutConfig__getParameter

- Kind: method
- Signature: (self, parameterType, default, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "parameterType", 
      "default", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_layout_config.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig._BonusLayoutConfig__loadLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_layout_config.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_layout_config.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig.getIsVisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_layout_config.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig.getPriority

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_layout_config.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_layout_config.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.BundlesConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BundlesConfig__bundles", 
    "getBundle", 
    "getBundleIDs", 
    "getBundles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.game_control.open_bundle_controller.BundlesConfig.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BundlesConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/server_settings.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.BundlesConfig.getBundleIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BundlesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/server_settings.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.BundlesConfig.getBundles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.BundlesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/server_settings.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.Event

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

### open_bundle.gui.game_control.open_bundle_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.Event", 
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

### open_bundle.gui.game_control.open_bundle_controller.EventManager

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

### open_bundle.gui.game_control.open_bundle_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventManager", 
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

### open_bundle.gui.game_control.open_bundle_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventManager"
}

### open_bundle.gui.game_control.open_bundle_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventManager", 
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

### open_bundle.gui.game_control.open_bundle_controller.EventsHandler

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

### open_bundle.gui.game_control.open_bundle_controller.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventsHandler", 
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

### open_bundle.gui.game_control.open_bundle_controller.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventsHandler", 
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

### open_bundle.gui.game_control.open_bundle_controller.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventsHandler", 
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

### open_bundle.gui.game_control.open_bundle_controller.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventsHandler", 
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

### open_bundle.gui.game_control.open_bundle_controller.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventsHandler", 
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

### open_bundle.gui.game_control.open_bundle_controller.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.EventsHandler", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext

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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext"
}

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.ILobbyContext", 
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

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController"
}

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### open_bundle.gui.game_control.open_bundle_controller.OPEN_BUNDLE_GAME_PARAMS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### open_bundle.gui.game_control.open_bundle_controller.OPEN_BUNDLE_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_OpenBundleController__clear", 
    "_OpenBundleController__createConfig", 
    "_OpenBundleController__getTimeToStatusChange", 
    "_OpenBundleController__lobbyContext", 
    "_OpenBundleController__onClientUpdated", 
    "_OpenBundleController__onServerSettingsChanged", 
    "_OpenBundleController__startNotifiers", 
    "_OpenBundleController__stop", 
    "_getEvents", 
    "bundleIDs", 
    "config", 
    "fini", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "init", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "selectRandomBattle"
  ], 
  "bases": [
    "open_bundle.skeletons.open_bundle_controller.IOpenBundleController", 
    "helpers.events_handler.EventsHandler"
  ]
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__createConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__getTimeToStatusChange

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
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

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__startNotifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController"
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.onLobbyInited

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "getTrackedByNameSections", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/sync_data.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData.getTrackedByNameSections

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/sync_data.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData.update

- Kind: method
- Signature: (self, clientDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/sync_data.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.RARE_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### open_bundle.gui.game_control.open_bundle_controller.SimpleNotifier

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

### open_bundle.gui.game_control.open_bundle_controller.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.SimpleNotifier", 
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

### open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SwitchHangarHelper__hangarSpace", 
    "_SwitchHangarHelper__tryCallAction", 
    "isRandomPrbActive", 
    "onPrbEntitySwitched", 
    "selectRandomBattle", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper._SwitchHangarHelper__tryCallAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/switch_hangar_helper.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper.isRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/switch_hangar_helper.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/switch_hangar_helper.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/switch_hangar_helper.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/switch_hangar_helper.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.UNIC_NOTIFICATION_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### open_bundle.gui.game_control.open_bundle_controller._logger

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

### open_bundle.gui.game_control.open_bundle_controller.g_playerEvents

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

### open_bundle.gui.game_control.open_bundle_controller.getServerUTCTime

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
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.parseBonusData

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/optional_bonuses.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.game_control.open_bundle_controller.partial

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

### open_bundle.gui.game_control.open_bundle_controller.serverSettingsChangeListener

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

- open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig._BonusLayoutConfig__getParameter (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig._BonusLayoutConfig__loadLayout (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig.clear (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig.getIsVisible (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig.getPriority (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig.init (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BonusLayoutConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.BundlesConfig — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.BundlesConfig.getBundle (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BundlesConfig — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.BundlesConfig.getBundleIDs (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BundlesConfig — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.BundlesConfig.getBundles (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.BundlesConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.EventManager — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.EventManager.clear (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.EventManager — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.EventManager.register (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.EventManager — DECLARES_PROPERTY → open_bundle.gui.game_control.open_bundle_controller.EventManager.hasAnyListener (Runtime property descriptor)
- open_bundle.gui.game_control.open_bundle_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.EventsHandler — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.EventsHandler._getCallbacks (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.EventsHandler — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.EventsHandler._getEvents (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.EventsHandler — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.EventsHandler._getListeners (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.EventsHandler — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.EventsHandler._getRestrictions (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.EventsHandler — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.EventsHandler._subscribe (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.EventsHandler — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.EventsHandler._unsubscribe (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.Event — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.Event.clear (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.clear (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.update (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_PROPERTY → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — DECLARES_PROPERTY → open_bundle.gui.game_control.open_bundle_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- open_bundle.gui.game_control.open_bundle_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController — DECLARES_PROPERTY → open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController — DECLARES_PROPERTY → open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.gui.game_control.open_bundle_controller.IOpenBundleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__clear (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__createConfig (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__getTimeToStatusChange (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__onClientUpdated (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__onServerSettingsChanged (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__startNotifiers (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._OpenBundleController__stop (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController._getEvents (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.fini (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.init (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.onAvatarBecomePlayer (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.onDisconnected (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.onLobbyInited (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_PROPERTY → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — DECLARES_PROPERTY → open_bundle.gui.game_control.open_bundle_controller.OpenBundleController.config (Runtime property descriptor)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleController — INHERITS → open_bundle.skeletons.open_bundle_controller.IOpenBundleController (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData.clear (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData.getTrackedByNameSections (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData.update (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.OpenBundleSyncData — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.SimpleNotifier — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper._SwitchHangarHelper__tryCallAction (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper.isRandomPrbActive (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper.onPrbEntitySwitched (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper — DECLARES_METHOD → open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper.stop (Runtime class dictionary)
- open_bundle.gui.game_control.open_bundle_controller.SwitchHangarHelper — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.game_control.open_bundle_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- open_bundle.gui.game_control.open_bundle_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- open_bundle.gui.game_control.open_bundle_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- open_bundle.gui.game_control.open_bundle_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:54Z | runtime_introspection | Read-only REPL inventory: 127 symbols and 121 relationships.
