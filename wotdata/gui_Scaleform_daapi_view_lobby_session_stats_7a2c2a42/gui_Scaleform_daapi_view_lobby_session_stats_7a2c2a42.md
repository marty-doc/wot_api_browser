# gui.Scaleform.daapi.view.lobby.session_stats runtime API

- Module: gui.Scaleform.daapi.view.lobby.session_stats
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:33:51Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.session_stats

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ComponentSettings", 
    "EVENT_BUS_SCOPE", 
    "PackageBusinessHandler", 
    "SESSION_STATS_CONSTANTS", 
    "SessionStatsPackageBusinessHandler", 
    "SessionStatsPopover", 
    "SessionStatsSettings", 
    "WindowLayer", 
    "absolute_import", 
    "app_settings", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "session_stats_overview", 
    "session_stats_popover", 
    "session_stats_settings", 
    "session_stats_settings_controller", 
    "session_stats_views", 
    "shared"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.ComponentSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "alias", 
      "name", 
      "parent"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "parent"
    ], 
    "code_flags": 16463, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SESSION_STATS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "SESSION_BATTLE_STATS_VIEW_LINKAGE", 
    "SESSION_BATTLE_STATS_VIEW_PY_ALIAS", 
    "SESSION_STATS_OVERVIEW_PY_ALIAS", 
    "SESSION_STATS_OVERVIEW_VIEW_LINKAGE", 
    "SESSION_STATS_POPOVER", 
    "SESSION_STATS_PROPS_AVERAGE_ASSIST", 
    "SESSION_STATS_PROPS_AVERAGE_DAMAGE", 
    "SESSION_STATS_PROPS_AVERAGE_FRAGS", 
    "SESSION_STATS_PROPS_AVERAGE_VEHICLE_LEVEL", 
    "SESSION_STATS_PROPS_AVERAGE_XP", 
    "SESSION_STATS_PROPS_BLOCKED_DAMAGE", 
    "SESSION_STATS_PROPS_FREE_XP", 
    "SESSION_STATS_PROPS_HELP_DAMAGE", 
    "SESSION_STATS_PROPS_INCOME_CREDITS", 
    "SESSION_STATS_PROPS_INCOME_CRYSTAL", 
    "SESSION_STATS_PROPS_NET_CREDITS", 
    "SESSION_STATS_PROPS_NET_CRYSTAL", 
    "SESSION_STATS_PROPS_RATIO_DAMAGE", 
    "SESSION_STATS_PROPS_RATIO_KILL", 
    "SESSION_STATS_PROPS_SPOTTED", 
    "SESSION_STATS_PROPS_SURVIVED_RATIO", 
    "SESSION_STATS_PROPS_WINS", 
    "SESSION_STATS_PROPS_WIN_RATE", 
    "SESSION_STATS_PROPS_WTR", 
    "SESSION_STATS_PROPS_XP", 
    "SESSION_STATS_SETTINGS_PY_ALIAS", 
    "SESSION_STATS_SETTINGS_VIEW_LINKAGE", 
    "SESSION_VEHICLE_STATS_VIEW_LINKAGE", 
    "SESSION_VEHICLE_STATS_VIEW_PY_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "onShowSettings", 
    "onShowStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta.SessionStatsPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_popover.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_popover.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_popover.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover.onShowSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_popover.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover.onShowStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_popover.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_SessionStatsSettings__getBattlesBlock", 
    "_SessionStatsSettings__getCommonBlocks", 
    "_SessionStatsSettings__getControlsData", 
    "_SessionStatsSettings__getEconomicsBlock", 
    "_SessionStatsSettings__getHeader", 
    "_SessionStatsSettings__setBattleSettingsStatus", 
    "_SessionStatsSettings__setSettings", 
    "_dispose", 
    "_populate", 
    "onClickApplyBtn", 
    "onClickBackBtn", 
    "onClickResetBtn", 
    "onSettingsInputChanged"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SessionStatsSettingsMeta.SessionStatsSettingsMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getBattlesBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getCommonBlocks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getControlsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getEconomicsBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__setBattleSettingsStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__setSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings.onClickApplyBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings.onClickBackBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings.onClickResetBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings.onSettingsInputChanged

- Kind: method
- Signature: (self, identifier, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "identifier", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.getBusinessHandlers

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/__init__.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.getContextMenuHandlers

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/__init__.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.getViewSettings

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/__init__.py", 
    "first_line": 17, 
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

- gui.Scaleform.daapi.view.lobby.session_stats.ComponentSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.SESSION_STATS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPackageBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover.onShowSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover.onShowStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover — INHERITS → gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta.SessionStatsPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getBattlesBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getCommonBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getControlsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getEconomicsBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__setBattleSettingsStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings.onClickApplyBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings.onClickBackBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings.onClickResetBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings.onSettingsInputChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings — INHERITS → gui.Scaleform.daapi.view.meta.SessionStatsSettingsMeta.SessionStatsSettingsMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats — IMPORTS → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats — IMPORTS → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats — IMPORTS → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats — IMPORTS → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats — IMPORTS → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats — IMPORTS → gui.Scaleform.daapi.view.lobby.session_stats.shared (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:33:51Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 48 relationships.
