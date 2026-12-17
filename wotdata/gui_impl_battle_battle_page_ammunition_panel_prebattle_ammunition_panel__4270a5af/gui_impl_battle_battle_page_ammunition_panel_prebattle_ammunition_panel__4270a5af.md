# gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view runtime API

- Module: gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:02Z
- Symbols: 96
- Resources: 0

## Runtime symbols

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "COMMAND_MAPPING", 
    "CONTROLS", 
    "CommandMapping", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "EventManager", 
    "GROUPS_MAP", 
    "GameEvent", 
    "ISettingsCore", 
    "PrebattleAmmunitionPanel", 
    "PrebattleAmmunitionPanelView", 
    "PrebattleAmmunitionPanelViewModel", 
    "R", 
    "SimpleTooltipContent", 
    "TYPE_CHECKING", 
    "TankSetupConstants", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_R_SIMPLE_TOOLTIPS", 
    "absolute_import", 
    "buildEquipmentSlotTooltipTextBySlotInfo", 
    "dependency", 
    "g_eventBus", 
    "makeShellTooltip"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.CONTROLS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BACK_DRAFT_INVERSION", 
    "KEYBOARD", 
    "KEYBOARD_IMPORTANT_BINDS", 
    "MOUSE_ARCADE_SENS", 
    "MOUSE_ASSIST_AIM_SENS", 
    "MOUSE_FREECAM_SENS", 
    "MOUSE_HORZ_INVERSION", 
    "MOUSE_SNIPER_SENS", 
    "MOUSE_STRATEGIC_SENS", 
    "MOUSE_VERT_INVERSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.EVENT_BUS_SCOPE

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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.Event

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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.Event", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.EventManager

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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.EventManager", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.EventManager"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.EventManager", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.GameEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore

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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore", 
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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "onCurrentShellChanged", 
    "onNextShellChanged"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanel._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/ammunition_panel.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanel.onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/ammunition_panel.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanel.onNextShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/ammunition_panel.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_PrebattleAmmunitionPanelView__addListeners", 
    "_PrebattleAmmunitionPanelView__ammunitionPanel", 
    "_PrebattleAmmunitionPanelView__changeSetup", 
    "_PrebattleAmmunitionPanelView__eventManager", 
    "_PrebattleAmmunitionPanelView__onChangeSetupByButton", 
    "_PrebattleAmmunitionPanelView__onChangeSetupByKey", 
    "_PrebattleAmmunitionPanelView__onSettingsApplied", 
    "_PrebattleAmmunitionPanelView__removeListeners", 
    "_PrebattleAmmunitionPanelView__settingsCore", 
    "_PrebattleAmmunitionPanelView__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoaded", 
    "_onLoading", 
    "createContextMenu", 
    "createToolTipContent", 
    "onSwitchLayout", 
    "onViewLoaded", 
    "setCurrentShellCD", 
    "setNextShellCD", 
    "setTimer", 
    "updateState", 
    "updateViewActive", 
    "updateViewVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__changeSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hudGroupID", 
      "newLayoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__onChangeSetupByButton

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__onChangeSetupByKey

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__onSettingsApplied

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._onLoading

- Kind: method
- Signature: (self, currShellCD, nextShellCD, state, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currShellCD", 
      "nextShellCD", 
      "state"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.setCurrentShellCD

- Kind: method
- Signature: (self, shellCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.setNextShellCD

- Kind: method
- Signature: (self, shellCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.setTimer

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.updateState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.updateViewActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.updateViewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "fullUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/prebattle_ammunition_panel_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "ammunitionPanel", 
    "getAmmunitionPanelType", 
    "getState", 
    "getTimeTillBattleStart", 
    "setState", 
    "setTimeTillBattleStart"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_panel_view_model.AmmunitionPanelViewModel"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/prebattle_ammunition_panel_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel.ammunitionPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel.getAmmunitionPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/prebattle_ammunition_panel_view_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/prebattle_ammunition_panel_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel.getTimeTillBattleStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/prebattle_ammunition_panel_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/prebattle_ammunition_panel_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel.setTimeTillBattleStart

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/prebattle_ammunition_panel_view_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.SimpleTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.SimpleTooltipContent._onLoading

- Kind: method
- Signature: (self, header, body, note, alert)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.SimpleTooltipContent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "header", 
      "body", 
      "note", 
      "alert"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/tooltip_window.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.SimpleTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.SimpleTooltipContent"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.TankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.TankSetupConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_constants.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings"
}

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.buildEquipmentSlotTooltipTextBySlotInfo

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

### gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.makeShellTooltip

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

- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.CONTROLS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.EventManager — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.EventManager.clear (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.EventManager — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.EventManager.register (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.EventManager — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.EventManager.hasAnyListener (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.Event — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.Event.clear (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.init (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.options (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel.getAmmunitionPanelType (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel.getState (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel.getTimeTillBattleStart (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel.setState (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel.setTimeTillBattleStart (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel.ammunitionPanel (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_panel_view_model.AmmunitionPanelViewModel (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__addListeners (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__changeSetup (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__onChangeSetupByButton (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__onChangeSetupByKey (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__onSettingsApplied (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._PrebattleAmmunitionPanelView__removeListeners (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._finalize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._onLoaded (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView._onLoading (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.createContextMenu (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.setCurrentShellCD (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.setNextShellCD (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.setTimer (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.updateState (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.updateViewActive (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.updateViewVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView.viewModel (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanelView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanel.onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanel.onNextShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.PrebattleAmmunitionPanel — INHERITS → gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.SimpleTooltipContent — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.SimpleTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.SimpleTooltipContent — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.SimpleTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.SimpleTooltipContent — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.TankSetupConstants — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewFlags — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view — IMPORTS → CommandMapping (Runtime module namespace reference)
- gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:02Z | runtime_introspection | Read-only REPL inventory: 96 symbols and 96 relationships.
