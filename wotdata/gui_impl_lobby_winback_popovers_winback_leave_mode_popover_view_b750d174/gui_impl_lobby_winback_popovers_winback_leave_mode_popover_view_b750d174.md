# gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view runtime API

- Module: gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:58Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "IWinbackController", 
    "ModeInfoTooltip", 
    "ModeSelectorPopoverEvent", 
    "PopOverViewImpl", 
    "R", 
    "ViewFlags", 
    "ViewSettings", 
    "WINBACK_BATTLE_TOKEN_DRAW_REASON", 
    "Winback", 
    "WinbackLeaveModePopoverView", 
    "WinbackLeaveModePopoverViewModel", 
    "dependency", 
    "g_eventBus", 
    "leaveWinbackMode", 
    "selectRandom", 
    "setWinbackSetting"
  ]
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerToken"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController"
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ModeInfoTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ModeSelectorPopoverEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "NAME"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.PopOverViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isCloseBtnVisible"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.PopOverViewImpl.isCloseBtnVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.PopOverViewImpl"
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewFlags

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

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewFlags", 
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

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings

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

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings", 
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

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings"
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings"
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings"
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings"
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings"
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WINBACK_BATTLE_TOKEN_DRAW_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MANUAL", 
    "REGULAR", 
    "SQUAD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.Winback

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE_SELECTOR_SETTINGS_BULLET_SHOWN", 
    "COMPLETED_STARTING_QUEST_COUNT", 
    "INTRO_SHOWN", 
    "WINBACK_SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_WinbackLeaveModePopoverView__onClick", 
    "_WinbackLeaveModePopoverView__updateBulletSetting", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_onLoading", 
    "_winbackController", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._WinbackLeaveModePopoverView__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/popovers/winback_leave_mode_popover_view.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._WinbackLeaveModePopoverView__updateBulletSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/popovers/winback_leave_mode_popover_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/popovers/winback_leave_mode_popover_view.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/popovers/winback_leave_mode_popover_view.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/popovers/winback_leave_mode_popover_view.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/popovers/winback_leave_mode_popover_view.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/popovers/winback_leave_mode_popover_view.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView"
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initialize", 
    "getBattlesCount", 
    "onClick", 
    "setBattlesCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/popovers/winback_leave_mode_popover_view_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/popovers/winback_leave_mode_popover_view_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel.setBattlesCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/popovers/winback_leave_mode_popover_view_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.leaveWinbackMode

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.selectRandom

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.setWinbackSetting

- Kind: function
- Signature: (settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settingName", 
      "settingValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/winback/winback_helpers.py", 
    "first_line": 42, 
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

- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.getQuestType (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isFinished (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ModeInfoTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ModeSelectorPopoverEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.PopOverViewImpl — DECLARES_PROPERTY → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.PopOverViewImpl — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WINBACK_BATTLE_TOKEN_DRAW_REASON — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel.setBattlesCount (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._WinbackLeaveModePopoverView__onClick (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._WinbackLeaveModePopoverView__updateBulletSetting (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._finalize (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._getEvents (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._initialize (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView._onLoading (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView — DECLARES_METHOD → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView — DECLARES_PROPERTY → gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView.viewModel (Runtime property descriptor)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.WinbackLeaveModePopoverView — INHERITS → gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view.Winback — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.popovers.winback_leave_mode_popover_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:58Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 45 relationships.
