# messenger.proto.bw_chat2.VOIPChatController runtime API

- Module: messenger.proto.bw_chat2.VOIPChatController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:45Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### messenger.proto.bw_chat2.VOIPChatController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTION_MESSAGE_TYPE", 
    "ARENA_BONUS_TYPE_IDS", 
    "BattleReplay", 
    "BigWorld", 
    "ClientActionMessage", 
    "CommandMapping", 
    "EVENT_BUS_SCOPE", 
    "GUI_SETTINGS", 
    "GameEvent", 
    "ISettingsCore", 
    "IVOIPChatController", 
    "LOG_WARNING", 
    "R", 
    "SOUND", 
    "VOIP", 
    "VOIPChatController", 
    "VOIP_SUPPORTED_API", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_eventBus", 
    "g_messengerEvents", 
    "getReadableKey"
  ]
}

### messenger.proto.bw_chat2.VOIPChatController.ACTION_MESSAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DYN_SQUAD", 
    "ERROR", 
    "FAIRPLAY_WARNING", 
    "PLAYER", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getMessage", 
    "getType", 
    "setMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

### messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage.setMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.EVENT_BUS_SCOPE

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

### messenger.proto.bw_chat2.VOIPChatController.GUI_SETTINGS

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

### messenger.proto.bw_chat2.VOIPChatController.GameEvent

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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore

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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore", 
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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore", 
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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore", 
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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore", 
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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore", 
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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore", 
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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore", 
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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore", 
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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore", 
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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore", 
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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore", 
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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore", 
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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore", 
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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore", 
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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore", 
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

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore"
}

### messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.ISettingsCore", 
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

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "enableCurrentChannel", 
    "invalidateInitialization", 
    "isCurrentChannelEnabled", 
    "isPlayerSpeaking", 
    "isReady", 
    "isVOIPEnabled", 
    "isVivox", 
    "requestCaptureDevices", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.enableCurrentChannel

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.invalidateInitialization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isCurrentChannelEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isPlayerSpeaking

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isVivox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.requestCaptureDevices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "firstTime", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.VOIPChatController.SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "ALT_VOICES", 
    "AMBIENT", 
    "ARTY_SHOT_ALERT_SOUND", 
    "BASS_BOOST", 
    "CAPTURE_DEVICES", 
    "DETECTION_ALERT_SOUND", 
    "EFFECTS", 
    "GAME_EVENT_AMBIENT", 
    "GAME_EVENT_EFFECTS", 
    "GAME_EVENT_GUI", 
    "GAME_EVENT_MUSIC", 
    "GAME_EVENT_VEHICLES", 
    "GAME_EVENT_VOICE", 
    "GUI", 
    "LOW_QUALITY", 
    "MASTER", 
    "MASTER_TOGGLE", 
    "MUSIC", 
    "MUSIC_HANGAR", 
    "NATIONS_VOICES", 
    "NIGHT_MODE", 
    "PHYSICS_QUALITY", 
    "SOUND_DEVICE", 
    "SOUND_QUALITY", 
    "SOUND_QUALITY_VISIBLE", 
    "SOUND_SPEAKERS", 
    "SUBTITLES", 
    "VEHICLES", 
    "VOICE_NOTIFICATION", 
    "VOIP_ENABLE", 
    "VOIP_ENABLE_CHANNEL", 
    "VOIP_MASTER", 
    "VOIP_MASTER_FADE", 
    "VOIP_MIC", 
    "VOIP_SUPPORTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_VOIPChatController__applyUserSettings", 
    "_VOIPChatController__callbacks", 
    "_VOIPChatController__captureDevicesCallbacks", 
    "_VOIPChatController__captureDevicesResponse", 
    "_VOIPChatController__failedResponse", 
    "_VOIPChatController__initResponse", 
    "_VOIPChatController__initialize", 
    "_VOIPChatController__initializeSettings", 
    "_VOIPChatController__onCaptureDeviceSet", 
    "_VOIPChatController__onJoinedChannel", 
    "_VOIPChatController__onLeftChannel", 
    "_VOIPChatController__onPlayerSpeaking", 
    "_VOIPChatController__onToggleChannelEnabled", 
    "_VOIPChatController__showMessage", 
    "enableCurrentChannel", 
    "invalidateInitialization", 
    "invalidateMicrophoneMute", 
    "isCurrentChannelEnabled", 
    "isPlayerSpeaking", 
    "isReady", 
    "isVOIPEnabled", 
    "isVivox", 
    "requestCaptureDevices", 
    "setMicrophoneMute", 
    "settingsCore", 
    "start", 
    "stop"
  ], 
  "bases": [
    "messenger.proto.interfaces.IVOIPChatController"
  ]
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__applyUserSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__captureDevicesResponse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__failedResponse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__initResponse

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__initialize

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__initializeSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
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

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onCaptureDeviceSet

- Kind: method
- Signature: (self, deviceName, success)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "deviceName", 
      "success"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onJoinedChannel

- Kind: method
- Signature: (self, channel, isTestChannel, isRejoin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "channel", 
      "isTestChannel", 
      "isRejoin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onLeftChannel

- Kind: method
- Signature: (self, channel, wasTestChannel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channel", 
      "wasTestChannel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onPlayerSpeaking

- Kind: method
- Signature: (self, accountDBID, isSpeak)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountDBID", 
      "isSpeak"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onToggleChannelEnabled

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__showMessage

- Kind: method
- Signature: (enable, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "enable", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.enableCurrentChannel

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.invalidateInitialization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.invalidateMicrophoneMute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isCurrentChannelEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isPlayerSpeaking

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isVivox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.requestCaptureDevices

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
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

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.setMicrophoneMute

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isMuted", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController.VOIPChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/VOIPChatController.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.VOIPChatController.VOIP_SUPPORTED_API

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LIVEKIT", 
    "VIVOX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.VOIPChatController.adisp_async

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

### messenger.proto.bw_chat2.VOIPChatController.adisp_process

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

### messenger.proto.bw_chat2.VOIPChatController.getReadableKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 217, 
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

- messenger.proto.bw_chat2.VOIPChatController.ACTION_MESSAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage.getMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage.getType (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage.setMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ClientActionMessage — INHERITS → messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.applySetting (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.applySettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.applyStorages (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.clearStorages (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.confirmChanges (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.fini (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.getApplyMethod (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.getSetting (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.init (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.isSettingChanged (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.packSettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.previewSetting (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.revertSettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_PROPERTY → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.interfaceScale (Runtime property descriptor)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_PROPERTY → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.isReady (Runtime property descriptor)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_PROPERTY → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.options (Runtime property descriptor)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_PROPERTY → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.serverSettings (Runtime property descriptor)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — DECLARES_PROPERTY → messenger.proto.bw_chat2.VOIPChatController.ISettingsCore.storages (Runtime property descriptor)
- messenger.proto.bw_chat2.VOIPChatController.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.enableCurrentChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.invalidateInitialization (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isCurrentChannelEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isPlayerSpeaking (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isReady (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isVOIPEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.isVivox (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.requestCaptureDevices (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.start (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController.stop (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.IVOIPChatController — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController.SOUND — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__applyUserSettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__captureDevicesResponse (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__failedResponse (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__initResponse (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__initialize (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__initializeSettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onCaptureDeviceSet (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onJoinedChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onLeftChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onPlayerSpeaking (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__onToggleChannelEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController._VOIPChatController__showMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.enableCurrentChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.invalidateInitialization (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.invalidateMicrophoneMute (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isCurrentChannelEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isPlayerSpeaking (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isReady (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isVOIPEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.isVivox (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.requestCaptureDevices (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.setMicrophoneMute (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.start (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — DECLARES_METHOD → messenger.proto.bw_chat2.VOIPChatController.VOIPChatController.stop (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController.VOIPChatController — INHERITS → messenger.proto.interfaces.IVOIPChatController (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController.VOIP_SUPPORTED_API — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- messenger.proto.bw_chat2.VOIPChatController — IMPORTS → BattleReplay (Runtime module namespace reference)
- messenger.proto.bw_chat2.VOIPChatController — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.proto.bw_chat2.VOIPChatController — IMPORTS → CommandMapping (Runtime module namespace reference)
- messenger.proto.bw_chat2.VOIPChatController — IMPORTS → VOIP (Runtime module namespace reference)
- messenger.proto.bw_chat2.VOIPChatController — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- messenger.proto.bw_chat2.VOIPChatController — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:45Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 74 relationships.
