# gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter runtime API

- Module: gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:26Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "EventSystemEntity", 
    "HangarVehicleEvent", 
    "IVehiclePlaylistsController", 
    "ManageableVehiclePlaylistsModel", 
    "ManageableVehiclePlaylistsPresenter", 
    "ViewComponent", 
    "args2params", 
    "dependency"
  ]
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EVENT_BUS_SCOPE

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

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.addRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.removeRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.HangarVehicleEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ON_CONTEXT_MENU_CLICKED", 
    "ON_HERO_TANK_DESTROY", 
    "ON_HERO_TANK_LOADED", 
    "ON_PLATOON_TANK_DESTROY", 
    "ON_PLATOON_TANK_LOADED", 
    "PLATOON_TANK_MARKER", 
    "SELECT_VEHICLE_IN_HANGAR"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "clearModifiedPlaylist", 
    "createPlaylist", 
    "deletePlaylist", 
    "discardModifiedPlaylist", 
    "generateId", 
    "getPlaylistDataByID", 
    "getSelectedID", 
    "initPlayLists", 
    "isEnabled", 
    "isModifiedPlaylistChanged", 
    "iterPlaylists", 
    "onDirtyClean", 
    "onEnabledStatusChanged", 
    "onModifiedPlaylistDiscarded", 
    "onPlaylistSaved", 
    "saveModifiedPlaylist", 
    "setInitialModifiedPlaylist", 
    "setModifiedPlaylistChanged", 
    "setSelectedID", 
    "simplePlayListParser", 
    "updateModifiedPlaylist"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.clearModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.createPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.deletePlaylist

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.discardModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.generateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.getPlaylistDataByID

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.initPlayLists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.isModifiedPlaylistChanged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.iterPlaylists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.saveModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.setInitialModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.setModifiedPlaylistChanged

- Kind: method
- Signature: (self, isChanged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.setSelectedID

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.simplePlayListParser

- Kind: method
- Signature: (self, pStrData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.updateModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "INVALID_VEHICLE_INTCD", 
    "_initialize", 
    "getIntCD", 
    "onReset", 
    "onSelectVehicle", 
    "setIntCD"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel.getIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel.setIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ManageableVehiclePlaylistsPresenter__handleContextMenuClicked", 
    "_ManageableVehiclePlaylistsPresenter__onClose", 
    "_ManageableVehiclePlaylistsPresenter__onSelectVehicle", 
    "_ManageableVehiclePlaylistsPresenter__updateModel", 
    "_ManageableVehiclePlaylistsPresenter__vehiclePlaylistsCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__handleContextMenuClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onSelectVehicle

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__updateModel

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.args2params

- Kind: function
- Signature: (*types)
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

- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.addListener (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.removeListener (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity — INHERITS → gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.HangarVehicleEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.clearModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.createPlaylist (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.deletePlaylist (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.discardModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.generateId (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.getPlaylistDataByID (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.getSelectedID (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.initPlayLists (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.iterPlaylists (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.saveModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.setInitialModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.setModifiedPlaylistChanged (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.setSelectedID (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.simplePlayListParser (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.updateModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.isModifiedPlaylistChanged (Runtime property descriptor)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel.getIntCD (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel.setIntCD (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__handleContextMenuClicked (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onClose (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onSelectVehicle (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:55:16Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 63 relationships.
