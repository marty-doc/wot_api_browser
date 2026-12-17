# gui.Scaleform.daapi.view.battle.shared.hint_panel.component runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.hint_panel.component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:56Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BattleHintPanel", 
    "BattleHintPanelMeta", 
    "BigWorld", 
    "CommandMapping", 
    "EVENT_BUS_SCOPE", 
    "GameEvent", 
    "GameplayStateID", 
    "HintPluginsCollection", 
    "IAbstractPeriodView", 
    "IGameplayLogic", 
    "PluginsCollection", 
    "SoundGroups", 
    "absolute_import", 
    "dependency", 
    "first", 
    "partial", 
    "plugins", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleHintPanel__gameplayLogic", 
    "_BattleHintPanel__getActiveHintData", 
    "_BattleHintPanel__invalidateBtnHint", 
    "_BattleHintPanel__makeHotKey", 
    "_BattleHintPanel__prepareAndShowHint", 
    "_createPlugins", 
    "_dispose", 
    "_finiPlugins", 
    "_initPlugins", 
    "_onPrebattleEnter", 
    "_populate", 
    "getActiveHint", 
    "onHideComplete", 
    "onPlaySound", 
    "removeBtnHint", 
    "setBtnHint", 
    "setPeriod"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleHintPanelMeta.BattleHintPanelMeta", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._BattleHintPanel__getActiveHintData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._BattleHintPanel__invalidateBtnHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRemoved"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._BattleHintPanel__makeHotKey

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._BattleHintPanel__prepareAndShowHint

- Kind: method
- Signature: (self, isRemoved)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRemoved"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._createPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._finiPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._initPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._onPrebattleEnter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.getActiveHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.onHideComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.onPlaySound

- Kind: method
- Signature: (self, soundType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.removeBtnHint

- Kind: method
- Signature: (self, btnID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "btnID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.setBtnHint

- Kind: method
- Signature: (self, btnID, hintData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "btnID", 
      "hintData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setDataS", 
    "as_toggleS", 
    "onHideComplete", 
    "onPlaySound"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta.as_setDataS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "hotKey", 
      "messageLeft", 
      "messageRight", 
      "offsetX", 
      "offsetY", 
      "reducedPanning", 
      "centeredMessage"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleHintPanelMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta.as_toggleS

- Kind: method
- Signature: (self, isShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isShow"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleHintPanelMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta.onHideComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleHintPanelMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta.onPlaySound

- Kind: method
- Signature: (self, soundType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleHintPanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.GameEvent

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.GameplayStateID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "ACCOUNT", 
    "ACCOUNT_ENTERING", 
    "ACCOUNT_EXITING", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ENTERING", 
    "AVATAR_EXITING", 
    "AVATAR_SHOW_GUI", 
    "BATTLE", 
    "BATTLE_REPLAY", 
    "BATTLE_REPLAY_FINISHED", 
    "BATTLE_REPLAY_LOADING", 
    "BATTLE_REPLAY_NEXT", 
    "BATTLE_REPLAY_PLAYING", 
    "BATTLE_REPLAY_REWIND", 
    "BATTLE_REPLAY_STARTING", 
    "BATTLE_REPLAY_VERSION_DIFFERS", 
    "LOGIN", 
    "OFFLINE", 
    "ONLINE", 
    "PREBATTLE", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_LOADING", 
    "SERVER_REPLAY_ENTERING", 
    "SERVER_REPLAY_EXITING", 
    "SYNCHRONIZATION", 
    "WAITING_MAIN_LOOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HintPluginsCollection__onMappingChanged", 
    "setPeriod", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.shared.utils.plugins.PluginsCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection._HintPluginsCollection__onMappingChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/component.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "hideCountdown", 
    "hideTotalTime", 
    "setAdditionalInfo", 
    "setCountdown", 
    "setPeriod", 
    "setState", 
    "setTotalTime", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "speed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.hideTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setAdditionalInfo

- Kind: method
- Signature: (self, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameplayStateIDs", 
      "observerLifetimeObj", 
      "enterFn", 
      "exitFn"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PluginsCollection__initArgs", 
    "_PluginsCollection__parentObjRef", 
    "_PluginsCollection__plugins", 
    "_invoke", 
    "addPlugins", 
    "fini", 
    "getPlugin", 
    "init", 
    "removePlugins", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection._invoke

- Kind: method
- Signature: (self, method, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.addPlugins

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "plugins", 
      "autoStart"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.getPlugin

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.init

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.removePlugins

- Kind: method
- Signature: (self, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.partial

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.component.viewitems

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

- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta.as_toggleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta.onHideComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta.onPlaySound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._BattleHintPanel__getActiveHintData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._BattleHintPanel__invalidateBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._BattleHintPanel__makeHotKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._BattleHintPanel__prepareAndShowHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._createPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._finiPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._initPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._onPrebattleEnter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.getActiveHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.onHideComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.onPlaySound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.removeBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.setBtnHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — INHERITS → gui.Scaleform.daapi.view.meta.BattleHintPanelMeta.BattleHintPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.GameplayStateID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection._HintPluginsCollection__onMappingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.HintPluginsCollection — INHERITS → gui.shared.utils.plugins.PluginsCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IAbstractPeriodView — INHERITS → gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic.tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection._invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.addPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.removePlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.PluginsCollection — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component — IMPORTS → CommandMapping (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component — IMPORTS → gui.Scaleform.daapi.view.battle.shared.hint_panel.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.component — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:56Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 73 relationships.
