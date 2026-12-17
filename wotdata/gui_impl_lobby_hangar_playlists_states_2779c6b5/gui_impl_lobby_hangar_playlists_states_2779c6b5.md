# gui.impl.lobby.hangar.playlists_states runtime API

- Module: gui.impl.lobby.hangar.playlists_states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:07Z
- Symbols: 141
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.playlists_states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "AllVehiclesState", 
    "AsyncEvent", 
    "AsyncReturn", 
    "BrokenPromiseError", 
    "CommonBattleQueueState", 
    "EVENT_BUS_SCOPE", 
    "EditVehiclePlaylistsState", 
    "Enum", 
    "EventsHandler", 
    "HangarState", 
    "IBlurController", 
    "IHangarSpace", 
    "IVehiclePlaylistsController", 
    "ImmediateSceneBlurConfig", 
    "LobbyState", 
    "LobbyStateDescription", 
    "NavigationEvent", 
    "PLAY_LISTS_SOUND_SPACE", 
    "PlaylistState", 
    "R", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "TopScopeTopLayerState", 
    "ViewSoundExtension", 
    "WeakMethodProxy", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "deepcopy", 
    "dependency", 
    "events", 
    "generateVehiclePlayListClasses", 
    "logging", 
    "registerStates", 
    "showSaveBeforeLeavePlaylistDialog", 
    "typing", 
    "wg_async"
  ]
}

### gui.impl.lobby.hangar.playlists_states.AllVehiclesState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype"
  ]
}

### gui.impl.lobby.hangar.playlists_states.AsyncEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

### gui.impl.lobby.hangar.playlists_states.AsyncEvent._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.AsyncEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "promise"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.AsyncEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.AsyncEvent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.AsyncEvent.is_set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.AsyncEvent.set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.AsyncEvent.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.AsyncEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.AsyncReturn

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

### gui.impl.lobby.hangar.playlists_states.BrokenPromiseError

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

### gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/states.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/states.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/states.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/states.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/states.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.EVENT_BUS_SCOPE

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

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState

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

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._EditVehiclePlaylistsState__handleRestrictedEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState", 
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

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._EditVehiclePlaylistsState__handleSwitchEnableFeature

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState", 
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

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._EditVehiclePlaylistsState__preventTransition

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState", 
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

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState", 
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

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState", 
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

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState", 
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

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState", 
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

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState", 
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

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState", 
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

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState", 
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

### gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState", 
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

### gui.impl.lobby.hangar.playlists_states.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.playlists_states.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.playlists_states.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.HangarState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype"
  ]
}

### gui.impl.lobby.hangar.playlists_states.HangarState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.HangarState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.HangarState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.HangarState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IBlurController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "createBlur", 
    "getSettingsByAlias"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.playlists_states.IBlurController.createBlur

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IBlurController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IBlurController.getSettingsByAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IBlurController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

### gui.impl.lobby.hangar.playlists_states.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IHangarSpace"
}

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController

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

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.clearModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.createPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.deletePlaylist

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.discardModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.generateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.getPlaylistDataByID

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.initPlayLists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.isModifiedPlaylistChanged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController"
}

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.iterPlaylists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.saveModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.setInitialModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.setModifiedPlaylistChanged

- Kind: method
- Signature: (self, isChanged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.setSelectedID

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.simplePlayListParser

- Kind: method
- Signature: (self, pStrData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.updateModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController", 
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

### gui.impl.lobby.hangar.playlists_states.ImmediateSceneBlurConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.playlists_states.LobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_LobbyState__onWindowStatusChanged", 
    "_LobbyState__shouldDisposeView", 
    "_LobbyState__subscribeToWindowChanges", 
    "_LobbyState__unsubscribeFromWindowChanges", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onViewExternallyDestroyed", 
    "addGuardTransition", 
    "addNavigationTransition", 
    "compareParams", 
    "getBackNavigationDescription", 
    "getMachine", 
    "getNavigationDescription", 
    "getViewKey", 
    "goBack", 
    "goTo", 
    "makeTransition", 
    "parentOf", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.impl.lobby.hangar.playlists_states.LobbyState._LobbyState__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueWindowId", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState._LobbyState__shouldDisposeView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState._LobbyState__subscribeToWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState.addGuardTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "targetViewState", 
      "condition", 
      "transitionType", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "TransitionType.INTERNAL", 
      "False"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "targetViewState", 
      "transitionType", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "TransitionType.INTERNAL", 
      "False"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "params", 
      "otherParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState.goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState.makeTransition

- Kind: method
- Signature: (self, transitionType, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitionType", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState.parentOf

- Kind: method
- Signature: (cls, childStateCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "childStateCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.LobbyStateDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.playlists_states.NavigationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent", 
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

### gui.impl.lobby.hangar.playlists_states.PLAY_LISTS_SOUND_SPACE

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
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.hangar.playlists_states.PlaylistState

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

### gui.impl.lobby.hangar.playlists_states.StateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.ViewSoundExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ViewSoundExtension__commonSoundManagers", 
    "destroySoundManager", 
    "initSoundManager", 
    "soundManager", 
    "startSoundSpace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.playlists_states.ViewSoundExtension.destroySoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.ViewSoundExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/sound_gui_manager.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.ViewSoundExtension.initSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.ViewSoundExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/sound_gui_manager.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.ViewSoundExtension.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.playlists_states.ViewSoundExtension"
}

### gui.impl.lobby.hangar.playlists_states.ViewSoundExtension.startSoundSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.playlists_states.ViewSoundExtension", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/sound_gui_manager.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.playlists_states._logger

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

### gui.impl.lobby.hangar.playlists_states.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "memo", 
      "_nil"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.generateVehiclePlayListClasses

- Kind: function
- Signature: (parentStateCls=<class 'gui.impl.lobby.hangar.base.proto_states.GeneratedHangarState'>, parentAllVehicleStateCls=<class 'gui.impl.lobby.hangar.base.proto_states.GeneratedAllVehiclesState'>, parentLobbyState=<class 'gui.lobby_state_machine.states.LobbyState'>)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "parentStateCls", 
      "parentAllVehicleStateCls", 
      "parentLobbyState"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/playlists_states.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "machine"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/playlists_states.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.playlists_states.showSaveBeforeLeavePlaylistDialog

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

### gui.impl.lobby.hangar.playlists_states.wg_async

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

- gui.impl.lobby.hangar.playlists_states.AllVehiclesState — INHERITS → gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.AsyncEvent._cancel (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.AsyncEvent.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.AsyncEvent.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.AsyncEvent.is_set (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.AsyncEvent.set (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.AsyncEvent — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.AsyncEvent.wait (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.AsyncEvent — INHERITS → wg_async.AsyncObject (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.CommonBattleQueueState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._EditVehiclePlaylistsState__handleRestrictedEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._EditVehiclePlaylistsState__handleSwitchEnableFeature (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._EditVehiclePlaylistsState__preventTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.EditVehiclePlaylistsState — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.Enum — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.HangarState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.HangarState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.HangarState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.HangarState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.HangarState — INHERITS → gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.IBlurController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IBlurController.createBlur (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IBlurController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IBlurController.getSettingsByAlias (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IBlurController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.playlists_states.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.playlists_states.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.playlists_states.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.playlists_states.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.playlists_states.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.playlists_states.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.playlists_states.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.playlists_states.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.playlists_states.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.playlists_states.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.playlists_states.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.clearModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.createPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.deletePlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.discardModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.generateId (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.getPlaylistDataByID (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.getSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.initPlayLists (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.iterPlaylists (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.saveModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.setInitialModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.setModifiedPlaylistChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.setSelectedID (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.simplePlayListParser (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.updateModifiedPlaylist (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_PROPERTY → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — DECLARES_PROPERTY → gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController.isModifiedPlaylistChanged (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.IVehiclePlaylistsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.ImmediateSceneBlurConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState.compareParams (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState.getMachine (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState.goBack (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState.goTo (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState.makeTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState.parentOf (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.LobbyState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.LobbyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.NavigationEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.NavigationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.PlaylistState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.TopScopeTopLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.ViewSoundExtension — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.ViewSoundExtension.destroySoundManager (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.ViewSoundExtension — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.ViewSoundExtension.initSoundManager (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.ViewSoundExtension — DECLARES_METHOD → gui.impl.lobby.hangar.playlists_states.ViewSoundExtension.startSoundSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.playlists_states.ViewSoundExtension — DECLARES_PROPERTY → gui.impl.lobby.hangar.playlists_states.ViewSoundExtension.soundManager (Runtime property descriptor)
- gui.impl.lobby.hangar.playlists_states.ViewSoundExtension — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.playlists_states — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.playlists_states — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.hangar.playlists_states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.hangar.playlists_states — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.playlists_states — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.playlists_states — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.playlists_states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:07Z | runtime_introspection | Read-only REPL inventory: 141 symbols and 142 relationships.
