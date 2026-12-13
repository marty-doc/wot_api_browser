# gui.impl.lobby.maps_training.maps_training_base_view runtime API

- Module: gui.impl.lobby.maps_training.maps_training_base_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:19Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### gui.impl.lobby.maps_training.maps_training_base_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CameraRelatedEvents", 
    "EVENT_BUS_SCOPE", 
    "IAppLoader", 
    "MapsTrainingBaseView", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "events", 
    "g_eventBus"
  ]
}

### gui.impl.lobby.maps_training.maps_training_base_view.CameraRelatedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.maps_training.maps_training_base_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_BACKGROUND_ALPHA", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "_onMouseOver3dScene", 
    "_onMoveSpace", 
    "_removeListeners", 
    "appLoader", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
}

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
}

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
}

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
}

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._onMouseOver3dScene

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
}

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._onMoveSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
}

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
}

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.impl.lobby.maps_training.maps_training_base_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewFlags"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl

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

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings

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

### gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.maps_training.maps_training_base_view.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._addListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._onMouseOver3dScene (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._onMoveSpace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_base_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:03Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 59 relationships.
