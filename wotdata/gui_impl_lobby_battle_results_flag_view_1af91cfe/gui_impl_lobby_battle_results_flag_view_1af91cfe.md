# gui.impl.lobby.battle_results.flag_view runtime API

- Module: gui.impl.lobby.battle_results.flag_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:13Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.flag_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "FlagView", 
    "FlagViewModel", 
    "FlagWindow", 
    "IRoutableView", 
    "R", 
    "SubstateRouter", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "_TEXTURE_PATH", 
    "getLobbyStateMachine"
  ]
}

### gui.impl.lobby.battle_results.flag_view.FlagView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_VIEW_MODEL", 
    "_VIEW_SETTINGS_LAYOUT_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getLsmStateClass", 
    "_onLoading", 
    "getRouterModel", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

### gui.impl.lobby.battle_results.flag_view.FlagView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagView"
}

### gui.impl.lobby.battle_results.flag_view.FlagView._getLsmStateClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagView"
}

### gui.impl.lobby.battle_results.flag_view.FlagView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagView"
}

### gui.impl.lobby.battle_results.flag_view.FlagView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagView"
}

### gui.impl.lobby.battle_results.flag_view.FlagView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagView"
}

### gui.impl.lobby.battle_results.flag_view.FlagViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DRAW", 
    "LOSE", 
    "WIN", 
    "_initialize", 
    "getAchievements", 
    "getAchievementsType", 
    "getRouterType", 
    "getWinStatus", 
    "router", 
    "setAchievements", 
    "setWinStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.flag_view.FlagViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagViewModel"
}

### gui.impl.lobby.battle_results.flag_view.FlagViewModel.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagViewModel"
}

### gui.impl.lobby.battle_results.flag_view.FlagViewModel.getAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagViewModel"
}

### gui.impl.lobby.battle_results.flag_view.FlagViewModel.getRouterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagViewModel"
}

### gui.impl.lobby.battle_results.flag_view.FlagViewModel.getWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagViewModel"
}

### gui.impl.lobby.battle_results.flag_view.FlagViewModel.router

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagViewModel"
}

### gui.impl.lobby.battle_results.flag_view.FlagViewModel.setAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagViewModel"
}

### gui.impl.lobby.battle_results.flag_view.FlagViewModel.setWinStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagViewModel"
}

### gui.impl.lobby.battle_results.flag_view.FlagWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.battle_results.flag_view.IRoutableView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.flag_view.IRoutableView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.IRoutableView"
}

### gui.impl.lobby.battle_results.flag_view.SubstateRouter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.impl.lobby.battle_results.flag_view.SubstateRouter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.SubstateRouter"
}

### gui.impl.lobby.battle_results.flag_view.SubstateRouter.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.SubstateRouter"
}

### gui.impl.lobby.battle_results.flag_view.SubstateRouter.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.SubstateRouter"
}

### gui.impl.lobby.battle_results.flag_view.SubstateRouter.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.SubstateRouter"
}

### gui.impl.lobby.battle_results.flag_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.impl.lobby.battle_results.flag_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

### gui.impl.lobby.battle_results.flag_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

### gui.impl.lobby.battle_results.flag_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

### gui.impl.lobby.battle_results.flag_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

### gui.impl.lobby.battle_results.flag_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

### gui.impl.lobby.battle_results.flag_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

### gui.impl.lobby.battle_results.flag_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

### gui.impl.lobby.battle_results.flag_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

### gui.impl.lobby.battle_results.flag_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

### gui.impl.lobby.battle_results.flag_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

### gui.impl.lobby.battle_results.flag_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

### gui.impl.lobby.battle_results.flag_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

### gui.impl.lobby.battle_results.flag_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

### gui.impl.lobby.battle_results.flag_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

### gui.impl.lobby.battle_results.flag_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### gui.impl.lobby.battle_results.flag_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewSettings"
}

### gui.impl.lobby.battle_results.flag_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewSettings"
}

### gui.impl.lobby.battle_results.flag_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewSettings"
}

### gui.impl.lobby.battle_results.flag_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewSettings"
}

### gui.impl.lobby.battle_results.flag_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewSettings"
}

### gui.impl.lobby.battle_results.flag_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewSettings"
}

### gui.impl.lobby.battle_results.flag_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view._TEXTURE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.battle_results.flag_view.getLobbyStateMachine

- Kind: function
- Signature: ()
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

- gui.impl.lobby.battle_results.flag_view.FlagViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.FlagViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.FlagViewModel.getAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.FlagViewModel.getAchievementsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.FlagViewModel.getRouterType (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.FlagViewModel.getWinStatus (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.FlagViewModel.setAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.FlagViewModel.setWinStatus (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.flag_view.FlagViewModel.router (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.FlagView — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.FlagView._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagView — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.FlagView._getLsmStateClass (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagView — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.FlagView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagView — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.FlagView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagView — DECLARES_PROPERTY → gui.impl.lobby.battle_results.flag_view.FlagView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.FlagView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.FlagView — INHERITS → gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.FlagWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.IRoutableView — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.IRoutableView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.IRoutableView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.SubstateRouter — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.SubstateRouter.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.SubstateRouter — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.SubstateRouter.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.SubstateRouter — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.SubstateRouter.isObservingState (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.SubstateRouter — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.SubstateRouter.onEnterState (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.SubstateRouter — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_results.flag_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_results.flag_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_results.flag_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_results.flag_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_results.flag_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.flag_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.battle_results.flag_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.battle_results.flag_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:10Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 59 relationships.
