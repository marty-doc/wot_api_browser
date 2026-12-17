# gui.impl.lobby.mode_selector.mode_selector_view runtime API

- Module: gui.impl.lobby.mode_selector.mode_selector_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:21Z
- Symbols: 237
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mode_selector.mode_selector_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "BattlePassCompletedTooltipView", 
    "BattlePassInProgressTooltipView", 
    "BrokenPromiseError", 
    "CachedBlur", 
    "EVENT_BUS_SCOPE", 
    "FullscreenModeSelectorEvent", 
    "IAppLoader", 
    "IGuiLoader", 
    "ILobbyContext", 
    "IWinbackController", 
    "LoadViewEvent", 
    "MODE_SELECTOR_SOUND_SPACE", 
    "ModeSelectorDataProvider", 
    "ModeSelectorModel", 
    "ModeSelectorTooltipsConstants", 
    "ModeSelectorView", 
    "ModeSubSelectorEvent", 
    "POP_UP_CRITERIA", 
    "QUEUE_TYPE", 
    "R", 
    "SFViewLoadParams", 
    "SimpleTooltipContent", 
    "SimplyFormatTooltipView", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "WinbackLeaveModePopoverView", 
    "WindowLayer", 
    "_BACKGROUND_ALPHA", 
    "_CONTENT_TOOLTIPS_KEY", 
    "_R_BACKPORT_TOOLTIP", 
    "_R_SIMPLE_TOOLTIP", 
    "_SIMPLE_TOOLTIPS_KEY", 
    "_SIMPLE_TOOLTIP_IDS", 
    "_getTooltipByContentIdMap", 
    "_logger", 
    "adisp", 
    "await_callback", 
    "backport", 
    "collectModeSelectorTooltips", 
    "createAndLoadBackportTooltipWindow", 
    "createSimpleIconTooltip", 
    "createSimpleTooltip", 
    "dependency", 
    "events", 
    "forwardAsFuture", 
    "g_eventBus", 
    "isHeaderNavigationPossible", 
    "logging", 
    "partial", 
    "registerModeSelectorTooltips", 
    "saveBattlePassStateForItems", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BattlePassCompletedTooltipView__battlePass", 
    "_BattlePassCompletedTooltipView__isAvailableTankmen", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView._BattlePassCompletedTooltipView__isAvailableTankmen

- Kind: method
- Signature: (self, shopPackages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shopPackages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_completed_tooltip_view.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_completed_tooltip_view.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView"
}

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_BattlePassInProgressTooltipView__battlePass", 
    "_BattlePassInProgressTooltipView__battleRoyaleController", 
    "_BattlePassInProgressTooltipView__battleType", 
    "_BattlePassInProgressTooltipView__createBattleRoyalePointsBlock", 
    "_BattlePassInProgressTooltipView__getAwards", 
    "_BattlePassInProgressTooltipView__getBattleRoyalePoints", 
    "_BattlePassInProgressTooltipView__lobbyContext", 
    "_BattlePassInProgressTooltipView__updateBattleRoyalePoints", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_customBattleTypeIcon", 
    "_hasRewardPoints", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__createBattleRoyalePointsBlock

- Kind: method
- Signature: (self, pointsByMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointsByMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getAwards

- Kind: method
- Signature: (self, chapterID, rewardsList, level, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterID", 
      "rewardsList", 
      "level", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getBattleRoyalePoints

- Kind: method
- Signature: (self, gameMode, externapPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameMode", 
      "externapPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__updateBattleRoyalePoints

- Kind: method
- Signature: (self, model, availableBPTier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "availableBPTier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._customBattleTypeIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView"
}

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._hasRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView"
}

### gui.impl.lobby.mode_selector.mode_selector_view.BrokenPromiseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur._CachedBlur__updateRects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.addRect

- Kind: method
- Signature: (self, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.changeRect

- Kind: method
- Signature: (self, rectId, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rectId", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur"
}

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur"
}

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.removeRect

- Kind: method
- Signature: (self, rectId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rectId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.EVENT_BUS_SCOPE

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

### gui.impl.lobby.mode_selector.mode_selector_view.FullscreenModeSelectorEvent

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

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext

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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController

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

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

### gui.impl.lobby.mode_selector.mode_selector_view.LoadViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.MODE_SELECTOR_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "MAX_COLUMN_SIZE", 
    "_ModeSelectorDataProvider__createItems", 
    "_ModeSelectorDataProvider__getItems", 
    "_ModeSelectorDataProvider__initializeItem", 
    "_ModeSelectorDataProvider__lobbyContext", 
    "_ModeSelectorDataProvider__onServerSettingsChange", 
    "_clearItem", 
    "_clearItems", 
    "_getModeSelectorLegacyItem", 
    "_getSelectedItem", 
    "_initializeModeSelectorItems", 
    "_items", 
    "_onCardChangeHandler", 
    "_updateItems", 
    "_updateItemsPosition", 
    "_updateSelection", 
    "dispose", 
    "forceRefresh", 
    "getItemByIndex", 
    "hasNewIndicator", 
    "isDemoButtonEnabled", 
    "isDemonstrator", 
    "itemList", 
    "onListChanged", 
    "onPrbEntitySwitched", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._ModeSelectorDataProvider__createItems

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._ModeSelectorDataProvider__getItems

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._ModeSelectorDataProvider__initializeItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._ModeSelectorDataProvider__onServerSettingsChange

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._clearItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._clearItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._getModeSelectorLegacyItem

- Kind: method
- Signature: (modeName, selectorItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "modeName", 
      "selectorItem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._getSelectedItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._initializeModeSelectorItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._onCardChangeHandler

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._updateItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selected"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._updateItemsPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._updateSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selected"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.forceRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.getItemByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.hasNewIndicator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.isDemoButtonEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.isDemonstrator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.itemList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.select

- Kind: method
- Signature: (modeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "modeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_data_provider.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getAreWidgetsVisible", 
    "getCardList", 
    "getCardListType", 
    "getIsContentVisible", 
    "getIsMapSelectionEnabled", 
    "getIsMapSelectionVisible", 
    "onInfoClicked", 
    "onItemClicked", 
    "onShowMapSelectionClicked", 
    "onShowWidgetsClicked", 
    "setAreWidgetsVisible", 
    "setCardList", 
    "setIsContentVisible", 
    "setIsMapSelectionEnabled", 
    "setIsMapSelectionVisible"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getAreWidgetsVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getCardList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getCardListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getIsContentVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getIsMapSelectionEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getIsMapSelectionVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setAreWidgetsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setCardList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setIsContentVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setIsMapSelectionEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setIsMapSelectionVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorTooltipsConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CALENDAR_TOOLTIP", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_LIGHT_CALENDAR_DAY_EXTENDED_INFO", 
    "DISABLED_TOOLTIP", 
    "EPIC_BATTLE_CALENDAR_TOOLTIP", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "FUN_RANDOM_CALENDAR_TOOLTIP", 
    "FUN_RANDOM_REWARDS", 
    "MAPBOX_CALENDAR_TOOLTIP", 
    "NOT_SUITABLE_VEHICLES_TOOLTIP", 
    "RANDOM_BP_PAUSED_TOOLTIP", 
    "RANKED_BATTLES_BONUS_TOOLTIP", 
    "RANKED_BATTLES_EFFICIENCY_TOOLTIP", 
    "RANKED_BATTLES_LEAGUE_TOOLTIP", 
    "RANKED_BATTLES_POSITION_TOOLTIP", 
    "RANKED_BATTLES_RANK_TOOLTIP", 
    "RANKED_CALENDAR_DAY_INFO_TOOLTIP", 
    "RANKED_STEP_TOOLTIP", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorTooltipsConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorTooltipsConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/tooltips/mode_selector_tooltips_constants.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ModeSelectorView__appLoader", 
    "_ModeSelectorView__dataProviderListChangeHandler", 
    "_ModeSelectorView__gui", 
    "_ModeSelectorView__handleEscape", 
    "_ModeSelectorView__handleHeaderNavigation", 
    "_ModeSelectorView__infoClickHandler", 
    "_ModeSelectorView__itemClickHandler", 
    "_ModeSelectorView__lobbyContext", 
    "_ModeSelectorView__onExternalBackgroundAlphaChange", 
    "_ModeSelectorView__restoreGraphics", 
    "_ModeSelectorView__showMapSelectionClickHandler", 
    "_ModeSelectorView__showWidgetsClickHandler", 
    "_ModeSelectorView__updateClickProcessing", 
    "_ModeSelectorView__updateContentVisibility", 
    "_ModeSelectorView__updateViewModel", 
    "_ModeSelectorView__winbackController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_areWidgetsVisible", 
    "_finalize", 
    "_initialize", 
    "_onLoaded", 
    "_onLoading", 
    "close", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "inputManager", 
    "layoutID", 
    "refresh", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__dataProviderListChangeHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__handleEscape

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__handleHeaderNavigation

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__infoClickHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__itemClickHandler

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__onExternalBackgroundAlphaChange

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__restoreGraphics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__showMapSelectionClickHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__showWidgetsClickHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__updateClickProcessing

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__updateContentVisibility

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__updateViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._onLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.inputManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSubSelectorEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CHANGE_VISIBILITY", 
    "CLICK_PROCESSING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.POP_UP_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.impl.lobby.mode_selector.mode_selector_view.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.SFViewLoadParams"
}

### gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent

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

### gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent._onLoading

- Kind: method
- Signature: (self, header, body, note, alert)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent"
}

### gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView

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
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView._onLoading

- Kind: method
- Signature: (self, header, body)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "header", 
      "body"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/tooltips/simply_format_tooltip.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView"
}

### gui.impl.lobby.mode_selector.mode_selector_view.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.ViewFlags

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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewFlags", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl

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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings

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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView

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

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._WinbackLeaveModePopoverView__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._WinbackLeaveModePopoverView__updateBulletSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView", 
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

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView"
}

### gui.impl.lobby.mode_selector.mode_selector_view.WindowLayer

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

### gui.impl.lobby.mode_selector.mode_selector_view._BACKGROUND_ALPHA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.lobby.mode_selector.mode_selector_view._CONTENT_TOOLTIPS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.mode_selector.mode_selector_view._SIMPLE_TOOLTIPS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.mode_selector.mode_selector_view._getTooltipByContentIdMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view._logger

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

### gui.impl.lobby.mode_selector.mode_selector_view.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.collectModeSelectorTooltips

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
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.createAndLoadBackportTooltipWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "parentWindow", 
      "tooltip", 
      "isSpecial", 
      "tooltipId", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.createSimpleIconTooltip

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tooltips/simple_tooltip.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.createSimpleTooltip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "parent", 
      "event", 
      "header", 
      "body"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/tooltips/simple_tooltip.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.forwardAsFuture

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.isHeaderNavigationPossible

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

### gui.impl.lobby.mode_selector.mode_selector_view.partial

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

### gui.impl.lobby.mode_selector.mode_selector_view.registerModeSelectorTooltips

- Kind: function
- Signature: (simpleTooltipIds, contentTooltipsMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "simpleTooltipIds", 
      "contentTooltipsMap"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.saveBattlePassStateForItems

- Kind: function
- Signature: (itemList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemList"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/__init__.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.mode_selector_view.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView._BattlePassCompletedTooltipView__isAvailableTankmen (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__createBattleRoyalePointsBlock (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getAwards (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__updateBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._hasRewardPoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._customBattleTypeIcon (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.addRect (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.changeRect (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.disable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.enable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.fini (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.removeRect (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.config (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.enabled (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.FullscreenModeSelectorEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.getQuestType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isFinished (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.LoadViewEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._ModeSelectorDataProvider__createItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._ModeSelectorDataProvider__getItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._ModeSelectorDataProvider__initializeItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._ModeSelectorDataProvider__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._clearItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._clearItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._getModeSelectorLegacyItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._getSelectedItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._initializeModeSelectorItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._onCardChangeHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._updateItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._updateItemsPosition (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._updateSelection (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.dispose (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.forceRefresh (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.getItemByIndex (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.select (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.hasNewIndicator (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.isDemoButtonEnabled (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.isDemonstrator (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.itemList (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getAreWidgetsVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getCardList (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getCardListType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getIsContentVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getIsMapSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getIsMapSelectionVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setAreWidgetsVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setCardList (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setIsContentVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setIsMapSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setIsMapSelectionVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorTooltipsConstants — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorTooltipsConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorTooltipsConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__dataProviderListChangeHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__handleEscape (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__handleHeaderNavigation (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__infoClickHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__itemClickHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__onExternalBackgroundAlphaChange (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__restoreGraphics (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__showMapSelectionClickHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__showWidgetsClickHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__updateClickProcessing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__updateContentVisibility (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__updateViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._finalize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.close (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.refresh (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.inputManager (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSubSelectorEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.SFViewLoadParams — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._WinbackLeaveModePopoverView__onClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._WinbackLeaveModePopoverView__updateBulletSetting (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._finalize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._getEvents (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView — DECLARES_METHOD → gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView — INHERITS → gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.mode_selector.mode_selector_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.mode_selector.mode_selector_view — IMPORTS → adisp (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:21Z | runtime_introspection | Read-only REPL inventory: 237 symbols and 228 relationships.
