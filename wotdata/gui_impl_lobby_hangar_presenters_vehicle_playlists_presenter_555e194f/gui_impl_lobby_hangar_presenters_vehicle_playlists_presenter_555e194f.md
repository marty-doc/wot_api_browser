# gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter runtime API

- Module: gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:38Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AsyncReturn", 
    "BrokenPromiseError", 
    "EditVehiclePlaylistsState", 
    "IVehiclePlaylistsController", 
    "PlaylistState", 
    "VehiclePlaylistsModel", 
    "VehiclePlaylistsPresenter", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getLobbyStateMachine", 
    "logging", 
    "showTypeParamPlaylistDialog", 
    "showVehicleHubOverview", 
    "wg_async"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.BrokenPromiseError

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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "STATE_ID", 
    "_EditVehiclePlaylistsState__RESTRICTED_EVENTS", 
    "_EditVehiclePlaylistsState__blurCtrl", 
    "_EditVehiclePlaylistsState__handleRestrictedEvent", 
    "_EditVehiclePlaylistsState__handleSwitchEnableFeature", 
    "_EditVehiclePlaylistsState__hangarSpace", 
    "_EditVehiclePlaylistsState__preventTransition", 
    "_EditVehiclePlaylistsState__soundExtension", 
    "_EditVehiclePlaylistsState__vehiclePlaylistsCtrl", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_VEHICLE_PLAYLISTS_BLUR_SETTINGS_KEY", 
    "_getEvents", 
    "_getRestrictions", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._EditVehiclePlaylistsState__handleRestrictedEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._EditVehiclePlaylistsState__handleSwitchEnableFeature

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16403, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/playlists_states.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._EditVehiclePlaylistsState__preventTransition

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/playlists_states.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/playlists_states.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/playlists_states.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/playlists_states.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/playlists_states.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/playlists_states.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/playlists_states.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/playlists_states.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/playlists_states.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController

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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.clearModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.createPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.deletePlaylist

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.discardModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.generateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.getPlaylistDataByID

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.initPlayLists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.isModifiedPlaylistChanged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.iterPlaylists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.saveModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.setInitialModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.setModifiedPlaylistChanged

- Kind: method
- Signature: (self, isChanged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.setSelectedID

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.simplePlayListParser

- Kind: method
- Signature: (self, pStrData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.updateModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.PlaylistState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EXISTING", 
    "NEW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getDirtyEdit", 
    "getEnabled", 
    "getSelectedID", 
    "getStorage", 
    "getStorageType", 
    "onCreate", 
    "onDelete", 
    "onDiscard", 
    "onGoToAboutVehicle", 
    "onModify", 
    "onSave", 
    "onSelect", 
    "onSetDirtyEdit", 
    "openDeleteConfirm", 
    "openImportConfirm", 
    "setDirtyEdit", 
    "setEnabled", 
    "setSelectedID", 
    "setStorage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_playlists_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getDirtyEdit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_playlists_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_playlists_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_playlists_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_playlists_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getStorageType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_playlists_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.setDirtyEdit

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_playlists_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_playlists_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.setSelectedID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_playlists_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.setStorage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_playlists_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_VehiclePlaylistsPresenter__closeDialog", 
    "_VehiclePlaylistsPresenter__goBack", 
    "_VehiclePlaylistsPresenter__onCreatePlaylist", 
    "_VehiclePlaylistsPresenter__onDeletePlaylist", 
    "_VehiclePlaylistsPresenter__onDirtyClean", 
    "_VehiclePlaylistsPresenter__onDirtyEditFlagChanged", 
    "_VehiclePlaylistsPresenter__onDiscardAndExit", 
    "_VehiclePlaylistsPresenter__onEnabledStatusChanged", 
    "_VehiclePlaylistsPresenter__onGoToAboutVehicle", 
    "_VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded", 
    "_VehiclePlaylistsPresenter__onModifyPlaylist", 
    "_VehiclePlaylistsPresenter__onOpenDeleteConfirm", 
    "_VehiclePlaylistsPresenter__onOpenImportConfirm", 
    "_VehiclePlaylistsPresenter__onPlaylistSaved", 
    "_VehiclePlaylistsPresenter__onSavePlaylist", 
    "_VehiclePlaylistsPresenter__onSelectPlaylist", 
    "_VehiclePlaylistsPresenter__performPlaylistCreation", 
    "_VehiclePlaylistsPresenter__performPlaylistDeletion", 
    "_VehiclePlaylistsPresenter__refillModel", 
    "_VehiclePlaylistsPresenter__showDeleteConfirmDialog", 
    "_VehiclePlaylistsPresenter__showImportConfirmDialog", 
    "_VehiclePlaylistsPresenter__showParamDialog", 
    "_VehiclePlaylistsPresenter__vehiclePlaylistsCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getSelectedID", 
    "_onLoading", 
    "_setSelectedID"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__closeDialog

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onCreatePlaylist

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDeletePlaylist

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyClean

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyEditFlagChanged

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDiscardAndExit

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onEnabledStatusChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onGoToAboutVehicle

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded

- Kind: method
- Signature: (self, playlistStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playlistStrID", 
      "playlistData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifyPlaylist

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenDeleteConfirm

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenImportConfirm

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onPlaylistSaved

- Kind: method
- Signature: (self, playlistID, playlist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playlistID", 
      "playlist"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSavePlaylist

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSelectPlaylist

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistCreation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playlistID", 
      "playlistData", 
      "skipRedirect"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistDeletion

- Kind: method
- Signature: (self, playlistID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playlistID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__refillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showDeleteConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showImportConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showParamDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._setSelectedID

- Kind: method
- Signature: (self, plID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_playlists_presenter.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent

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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent", 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter._logger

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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.getLobbyStateMachine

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
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.showTypeParamPlaylistDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.showVehicleHubOverview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "intCD", 
      "vehicleStrCD", 
      "style", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.wg_async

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._EditVehiclePlaylistsState__handleRestrictedEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._EditVehiclePlaylistsState__handleSwitchEnableFeature (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._EditVehiclePlaylistsState__preventTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.EditVehiclePlaylistsState — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.clearModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.createPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.deletePlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.discardModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.generateId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.getPlaylistDataByID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.getSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.initPlayLists (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.iterPlaylists (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.saveModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.setInitialModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.setModifiedPlaylistChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.setSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.simplePlayListParser (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.updateModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController.isModifiedPlaylistChanged (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.IVehiclePlaylistsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.PlaylistState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getDirtyEdit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getStorage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.getStorageType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.setDirtyEdit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.setSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel.setStorage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__closeDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__goBack (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onCreatePlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDeletePlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyClean (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDirtyEditFlagChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onDiscardAndExit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onEnabledStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onGoToAboutVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifiedPlaylistDiscarded (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onModifyPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenDeleteConfirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onOpenImportConfirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onPlaylistSaved (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSavePlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__onSelectPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistCreation (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__performPlaylistDeletion (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__refillModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showDeleteConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showImportConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._VehiclePlaylistsPresenter__showParamDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._getSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter._setSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.VehiclePlaylistsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_playlists_presenter — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:38Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 98 relationships.
