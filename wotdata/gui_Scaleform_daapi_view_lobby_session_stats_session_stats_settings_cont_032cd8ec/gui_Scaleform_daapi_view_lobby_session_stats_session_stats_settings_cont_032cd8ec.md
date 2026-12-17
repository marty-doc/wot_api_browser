# gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller runtime API

- Module: gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:33:57Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "DEFAULT_CORE_SETTINGS", 
    "Event", 
    "IItemsCache", 
    "ISettingsCore", 
    "MAX_STATS", 
    "SESSION_STATS", 
    "SessionStatsSettingsController", 
    "_logger", 
    "absolute_import", 
    "copy", 
    "dependency", 
    "logging"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.MAX_STATS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BATTLES_TAB", 
    "CURRENT_TAB", 
    "ECONOMIC_BLOCK_VIEW", 
    "ECONOMIC_BLOCK_VIEW_WITHOUT_SPENDING", 
    "ECONOMIC_BLOCK_VIEW_WITH_SPENDING", 
    "IS_NEEDED_SAVE_CURRENT_TAB", 
    "IS_NOT_NEEDED_RESET_STATS_EVERY_DAY", 
    "ONLY_ONCE_HINT_SHOWN_FIELD", 
    "SHOW_AVERAGE_DAMAGE", 
    "SHOW_AVERAGE_FRAGS", 
    "SHOW_AVERAGE_VEHICLE_LEVEL", 
    "SHOW_AVERAGE_XP", 
    "SHOW_BLOCKED_DAMAGE", 
    "SHOW_HELP_DAMAGE", 
    "SHOW_RATIO_DAMAGE", 
    "SHOW_RATIO_KILL", 
    "SHOW_SPOTTED", 
    "SHOW_SURVIVED_RATE", 
    "SHOW_WINS", 
    "SHOW_WIN_RATE", 
    "SHOW_WTR", 
    "VEHICLES_TAB", 
    "getAccountEfficiencyBlock", 
    "getCommonBlock", 
    "getEconomicBlockView", 
    "getEfficiencyBlock", 
    "getImmutableEfficiencyBlockParameters", 
    "getVehiclesEfficiencyBlock"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getAccountEfficiencyBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getCommonBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getEconomicBlockView

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getEfficiencyBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getImmutableEfficiencyBlockParameters

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getVehiclesEfficiencyBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SessionStatsSettingsController__updateSettingsCache", 
    "getDefaultSettings", 
    "getSettings", 
    "itemsCache", 
    "setCurrentTab", 
    "setDefaultSettings", 
    "setSettings", 
    "settingsCore", 
    "start", 
    "stop", 
    "validateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController._SessionStatsSettingsController__updateSettingsCache

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings_controller.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.getDefaultSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings_controller.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.setCurrentTab

- Kind: method
- Signature: (self, currentTab)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentTab"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.setDefaultSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings_controller.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.validateSettings

- Kind: method
- Signature: (settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_settings_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getAccountEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getCommonBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getEconomicBlockView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getImmutableEfficiencyBlockParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS.getVehiclesEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SESSION_STATS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController._SessionStatsSettingsController__updateSettingsCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.getDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.setCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.setDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController.validateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller.SessionStatsSettingsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller — IMPORTS → copy (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:33:57Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 53 relationships.
