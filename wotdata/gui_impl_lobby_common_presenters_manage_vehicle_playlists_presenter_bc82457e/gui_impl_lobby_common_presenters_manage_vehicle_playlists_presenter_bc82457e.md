# gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter runtime API

- Module: gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:23Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.addRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity.removeRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.EventSystemEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.HangarVehicleEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "attribute_count": 21, 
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
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.createPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "plStrID", 
      "playlistData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.deletePlaylist

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plStrID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.discardModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.generateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.getPlaylistDataByID

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plStrID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.initPlayLists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.saveModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.setInitialModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "plStrID", 
      "playlistData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.setModifiedPlaylistChanged

- Kind: method
- Signature: (self, isChanged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isChanged"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.setSelectedID

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "val"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.simplePlayListParser

- Kind: method
- Signature: (self, pStrData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pStrData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController.updateModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "plStrID", 
      "playlistData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/manageable_vehicle_playlists_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel.getIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/manageable_vehicle_playlists_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel.setIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/manageable_vehicle_playlists_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/manage_vehicle_playlists_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/manage_vehicle_playlists_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__onSelectVehicle

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._ManageableVehiclePlaylistsPresenter__updateModel

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/manage_vehicle_playlists_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/manage_vehicle_playlists_presenter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/manage_vehicle_playlists_presenter.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ManageableVehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/manage_vehicle_playlists_presenter.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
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
  "attribute_count": 25, 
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
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.manage_vehicle_playlists_presenter.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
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

- 2026-12-17T12:19:23Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 63 relationships.
