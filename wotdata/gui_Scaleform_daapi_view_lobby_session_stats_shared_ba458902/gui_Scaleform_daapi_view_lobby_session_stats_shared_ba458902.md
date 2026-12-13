# gui.Scaleform.daapi.view.lobby.session_stats.shared runtime API

- Module: gui.Scaleform.daapi.view.lobby.session_stats.shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:44Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.session_stats.shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "R", 
    "SESSION_STATS", 
    "SESSION_STATS_CONSTANTS", 
    "SessionStatsSettingsController", 
    "_ECONOMIC_DATA", 
    "_EFFICIENT_DATA", 
    "_INFOTIP_PRECISION", 
    "_PROP_ID_TO_POSITIVE_VALUE_STYLE_MAP", 
    "_VIEW_ECONOMIC_DATA_WITHOUT_SPENIDNG", 
    "_VIEW_ECONOMIC_DATA_WITH_SPENIDNG", 
    "absolute_import", 
    "backport", 
    "getDeltaAsData", 
    "getNationIcon", 
    "getSessionStatsPropImage", 
    "makeHtmlString", 
    "makeTooltip", 
    "makeTooltipData", 
    "nations", 
    "packBattleEfficiencyData", 
    "packEfficiencyPropData", 
    "packLastBattleData", 
    "packTotalData", 
    "packTotalPropData", 
    "precisionFormat", 
    "processRatioValue", 
    "text_styles", 
    "toIntegral", 
    "toNiceNumber", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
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

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getAccountEfficiencyBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getCommonBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getEconomicBlockView

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getEfficiencyBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getImmutableEfficiencyBlockParameters

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getVehiclesEfficiencyBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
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

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController._SessionStatsSettingsController__updateSettingsCache

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.getDefaultSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.setCurrentTab

- Kind: method
- Signature: (self, currentTab)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.setDefaultSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.validateSettings

- Kind: method
- Signature: (settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared._INFOTIP_PRECISION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.getDeltaAsData

- Kind: function
- Signature: (deltaVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.getNationIcon

- Kind: function
- Signature: (nationID, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.getSessionStatsPropImage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.makeTooltipData

- Kind: function
- Signature: (header, resId, total)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.packBattleEfficiencyData

- Kind: function
- Signature: (data, parameters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.packEfficiencyPropData

- Kind: function
- Signature: (randomStats, sessionStats, accountWtr, propId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.packLastBattleData

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.packTotalData

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.packTotalPropData

- Kind: function
- Signature: (sessionStats, propId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.precisionFormat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.processRatioValue

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.toIntegral

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.toNiceNumber

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.shared.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getAccountEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getCommonBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getEconomicBlockView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getImmutableEfficiencyBlockParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS.getVehiclesEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SESSION_STATS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController._SessionStatsSettingsController__updateSettingsCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.getDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.setCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.setDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController.validateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.shared.SessionStatsSettingsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.shared — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.shared — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.shared — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:44Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 21 relationships.
