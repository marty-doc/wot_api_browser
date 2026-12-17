# gui.Scaleform.daapi.view.lobby.formatters.tooltips runtime API

- Module: gui.Scaleform.daapi.view.lobby.formatters.tooltips
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:18Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.formatters.tooltips

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BLOCKS_TOOLTIP_TYPES", 
    "IConnectionManager", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "_MODENAME_TO_PO_FILE", 
    "_getTimeBlock", 
    "_packPeriods", 
    "_packTimeBlock", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatDate", 
    "formatters", 
    "getScheduleBlock", 
    "getTimeTableBlock", 
    "natsorted", 
    "packCalendarBlock", 
    "packTimeTableHeaderBlock", 
    "text_styles", 
    "time_utils", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.BLOCKS_TOOLTIP_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "ALIGN_CENTER", 
    "ALIGN_LEFT", 
    "ALIGN_RIGHT", 
    "LAYOUT_HORIZONTAL", 
    "LAYOUT_VERTICAL", 
    "TOOLTIP_ABILITY_BATTLE_RANK_BLOCK", 
    "TOOLTIP_ABILITY_BATTLE_RANK_ITEM_BLOCK", 
    "TOOLTIP_ACTION_TEXT_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_ADVANCED_CLIP_BLOCK_LINKAGE", 
    "TOOLTIP_ADVANCED_KEY_BLOCK_LINKAGE", 
    "TOOLTIP_ATLASICON_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_BADGE_INFO_BLOCK_LINKAGE", 
    "TOOLTIP_BATTLE_ROYALE_META_LEVEL_BLOCK_LINKAGE", 
    "TOOLTIP_BLUEPRINT_BLOCK_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_COMPLEX_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_ELITE_VEHICLE_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_LOCK_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_NORMAL_VEHICLE_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_WHITE_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_WIDE_AWARD_BIG_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_WIDE_AWARD_SMALL_BG_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_AWARD_BG_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_GOLD_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_GRAY_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_VIOLET_BIG_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_VIOLET_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_YELLOW_LIGHT_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_YELLOW_LINKAGE", 
    "TOOLTIP_COMPOUND_PRICE_BLOCK_LINKAGE", 
    "TOOLTIP_COUNTER_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_CREW_SKILLS_BLOCK_LINKAGE", 
    "TOOLTIP_CUSTOMIZATION_ITEM_PROPERTY_BLOCK_LINKAGE", 
    "TOOLTIP_DASHLINE_ITEM_PRICE_BLOCK_LINKAGE", 
    "TOOLTIP_EPIC_BATTLE_META_LEVEL_BLOCK_LINKAGE", 
    "TOOLTIP_EPIC_PROGRESS_BLOCK_LINKAGE", 
    "TOOLTIP_GROUP_BLOCK_LINKAGE", 
    "TOOLTIP_IMAGETEXT_BLOCK_LINKAGE", 
    "TOOLTIP_IMAGE_BLOCK_LINKAGE", 
    "TOOLTIP_IMAGE_BLOCK_NON_HISTORICAL_LINKAGE", 
    "TOOLTIP_IMAGE_BLOCK_RARITY_HEADER_LINKAGE", 
    "TOOLTIP_IMAGE_TEXT_BLOCK_PROGRESSIVE_LINKAGE", 
    "TOOLTIP_ITEM_TITLE_DESC_BLOCK_LANKAGE", 
    "TOOLTIP_META_LEVEL_PROGRESS_BLOCK_LINKAGE", 
    "TOOLTIP_OPT_DEVICE_SLOT_BLOCK", 
    "TOOLTIP_QUEST_OR_CONDITION_BLOCK_LINKAGE", 
    "TOOLTIP_QUEST_PROGRESS_BLOCK_LINKAGE", 
    "TOOLTIP_QUEST_REWARD_ITEM_BLOCK_LINKAGE", 
    "TOOLTIP_RANK_BLOCK_LINKAGE", 
    "TOOLTIP_RENDERER_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_SALE_TEXT_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_SESSION_STATS_EFFICIENCY_PARAM_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_BATTLE_EFFICIENCY_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_BATTLE_RESULTS_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_HEADER_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_STATUS_BLOCK", 
    "TOOLTIP_STATUS_DELTA_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_BETWEEN_LINE_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_BLOCK_TWO_COL_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_BLOCK_TWO_COL_WITH_ICONS_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_WITH_ICON_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_WITH_BG_BLOCK_LINKAGE", 
    "TOOLTIP_TILE_LIST_BLOCK_LINKAGE", 
    "TOOLTIP_TITLE_BLOCK_LINKAGE", 
    "TOOLTIP_TITLE_DESC_PARAMETER_WITH_ICON_BLOCK_LINKAGE", 
    "TOOLTIP_VEHICLE_HEADER_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "HISTORICAL", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANKED", 
    "SORTIE", 
    "STORY_MODE", 
    "UNIT", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips._getTimeBlock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "isSeasonStarted", 
      "tillEnd", 
      "timeStamp", 
      "modeName", 
      "timeStringGetter", 
      "leftPadding"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/formatters/tooltips.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips._packPeriods

- Kind: function
- Signature: (periods, modeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "periods", 
      "modeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/formatters/tooltips.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips._packTimeBlock

- Kind: function
- Signature: (message, timeStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "message", 
      "timeStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/formatters/tooltips.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.formatDate

- Kind: function
- Signature: (dateFormat, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "dateFormat", 
      "timestamp"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/time_formatters.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.getScheduleBlock

- Kind: function
- Signature: (modeCtrl, modeName, actualSeason, seasonIsStarted, timeStringGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "modeCtrl", 
      "modeName", 
      "actualSeason", 
      "seasonIsStarted", 
      "timeStringGetter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/formatters/tooltips.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.getTimeTableBlock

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

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.natsorted

- Kind: function
- Signature: (seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seq"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/c11n_writers.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.packCalendarBlock

- Kind: function
- Signature: (modeCtrl, selectedTime, modeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "modeCtrl", 
      "selectedTime", 
      "modeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/formatters/tooltips.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.formatters.tooltips.packTimeTableHeaderBlock

- Kind: function
- Signature: (modeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "modeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/formatters/tooltips.py", 
    "first_line": 100, 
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

- gui.Scaleform.daapi.view.lobby.formatters.tooltips.BLOCKS_TOOLTIP_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips.SELECTOR_BATTLE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips — IMPORTS → gui.shared.tooltips.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.formatters.tooltips — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:18Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 31 relationships.
