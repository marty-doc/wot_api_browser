# gui.Scaleform.daapi.view.common.waiting_transitions runtime API

- Module: gui.Scaleform.daapi.view.common.waiting_transitions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:48Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.common.waiting_transitions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "ExternalFlashComponent", 
    "ExternalFlashSettings", 
    "GameEvent", 
    "ISettingsCore", 
    "IWaitingWidget", 
    "R", 
    "ROOT_SWF_CONSTANTS", 
    "SCALEFORM", 
    "TransitionMode", 
    "WaitingTransition", 
    "WaitingTransitionMeta", 
    "_DEFAULT_MOVIE_BACKGROUND_ALPHA", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "logging"
  ]
}

### gui.Scaleform.daapi.view.common.waiting_transitions.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ExternalFlashComponent__invokeUnregisterEvent", 
    "_ExternalFlashComponent__tryToInvokeRegisterEvent", 
    "afterCreate", 
    "alias", 
    "close", 
    "createExternalComponent", 
    "getScale", 
    "getSize", 
    "invokeRegisterComponentForReplay", 
    "owner", 
    "setOwner", 
    "setScale", 
    "setSize", 
    "startPlugins"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
    "gui.Scaleform.daapi.view.external_components.IExternalFlashComponent"
  ]
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent._ExternalFlashComponent__invokeUnregisterEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent._ExternalFlashComponent__tryToInvokeRegisterEvent

- Kind: method
- Signature: (self, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "step"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.afterCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.createExternalComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.getScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.getSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.invokeRegisterComponentForReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.owner

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.setOwner

- Kind: method
- Signature: (self, owner)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "owner"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.setScale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.setSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.startPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/external_components.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ExternalFlashSettings(alias, url, rootPath, initCallback)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alias", 
    "initCallback", 
    "rootPath", 
    "url"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExternalFlashSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExternalFlashSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings.initCallback

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings.rootPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.GameEvent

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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore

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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget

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

### gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.setBackgroundImage

- Kind: method
- Signature: (self, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.setCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.showWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget", 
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

### gui.Scaleform.daapi.view.common.waiting_transitions.ROOT_SWF_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BATTLE_CROSSHAIRS_REGISTER_CALLBACK", 
    "BATTLE_VEHICLE_MARKERS_REGISTER_CALLBACK", 
    "WAITING_TRANSITION_CALLBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.waiting_transitions.TransitionMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "PERMANENT_MESSAGE", 
    "SHOW_BACKGROUND", 
    "TRIGGER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_WaitingTransition__onAppResolutionChanged", 
    "_WaitingTransition__setupBackground", 
    "afterCreate", 
    "beforeDelete", 
    "hideWaiting", 
    "isInTransitionMode", 
    "setTransitionMode", 
    "settingsCore", 
    "showWaiting"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent", 
    "gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta", 
    "skeletons.gui.app_loader.IWaitingWidget"
  ]
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition._WaitingTransition__onAppResolutionChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/waiting_transitions.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition._WaitingTransition__setupBackground

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/waiting_transitions.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.afterCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/waiting_transitions.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.beforeDelete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/waiting_transitions.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/waiting_transitions.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.isInTransitionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/waiting_transitions.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.setTransitionMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/waiting_transitions.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.showWaiting

- Kind: method
- Signature: (self, messageID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "messageID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/waiting_transitions.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_hideBGS", 
    "as_setTransitionTextS", 
    "as_showBGS", 
    "as_updateStageS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta"
  ]
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta.as_hideBGS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WaitingTransitionMeta.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta.as_setTransitionTextS

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WaitingTransitionMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta.as_showBGS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WaitingTransitionMeta.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta.as_updateStageS

- Kind: method
- Signature: (self, width, height, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "width", 
      "height", 
      "scale"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WaitingTransitionMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.waiting_transitions._DEFAULT_MOVIE_BACKGROUND_ALPHA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.common.waiting_transitions._logger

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

- gui.Scaleform.daapi.view.common.waiting_transitions.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent._ExternalFlashComponent__invokeUnregisterEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent._ExternalFlashComponent__tryToInvokeRegisterEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.afterCreate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.createExternalComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.getScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.getSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.invokeRegisterComponentForReplay (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.setOwner (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.setSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.startPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent.owner (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent — INHERITS → gui.Scaleform.daapi.view.external_components.IExternalFlashComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashComponent — INHERITS → gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings.initCallback (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings.rootPath (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ExternalFlashSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.waiting_transitions.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.setBackgroundImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.setCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget.showWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.IWaitingWidget — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.ROOT_SWF_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.TransitionMode — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta.as_hideBGS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta.as_setTransitionTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta.as_showBGS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta.as_updateStageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransitionMeta — INHERITS → gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition._WaitingTransition__onAppResolutionChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition._WaitingTransition__setupBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.afterCreate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.beforeDelete (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.isInTransitionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.setTransitionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition — DECLARES_METHOD → gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition.showWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition — INHERITS → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition — INHERITS → gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions.WaitingTransition — INHERITS → skeletons.gui.app_loader.IWaitingWidget (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.waiting_transitions — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.waiting_transitions — IMPORTS → SCALEFORM (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.waiting_transitions — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.waiting_transitions — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.waiting_transitions — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:48Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 77 relationships.
