# gui.impl.lobby.maps_blacklist.states runtime API

- Module: gui.impl.lobby.maps_blacklist.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:05Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.impl.lobby.maps_blacklist.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "GuiImplViewLobbyState", 
    "LobbyStateDescription", 
    "MapsBlacklistState", 
    "MapsBlacklistView", 
    "R", 
    "ScopeTemplates", 
    "SubScopeTopLayerState", 
    "ViewKey", 
    "backport", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

### gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_focusView", 
    "_getViewLoadCtx", 
    "_getViewLoadParams", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "view", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState._getViewLoadParams

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.LobbyStateDescription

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

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/states.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MapsBlacklistView__applyFilter", 
    "_MapsBlacklistView__gameSession", 
    "_MapsBlacklistView__getDisabledMap", 
    "_MapsBlacklistView__hasFreeOrExpiredSlots", 
    "_MapsBlacklistView__initFilterData", 
    "_MapsBlacklistView__lobbyContext", 
    "_MapsBlacklistView__mapNameToID", 
    "_MapsBlacklistView__onDestroy", 
    "_MapsBlacklistView__onFilterReset", 
    "_MapsBlacklistView__onFilterSelected", 
    "_MapsBlacklistView__onMapAddToBlacklist", 
    "_MapsBlacklistView__onMapRemoveFromBlacklist", 
    "_MapsBlacklistView__onServerSettingsChanged", 
    "_MapsBlacklistView__onShopOpenPremium", 
    "_MapsBlacklistView__onShopOpenWotPlus", 
    "_MapsBlacklistView__onWindowClose", 
    "_MapsBlacklistView__onWotPlusChanged", 
    "_MapsBlacklistView__sendMapChangingRequest", 
    "_MapsBlacklistView__sendMapRemovingRequest", 
    "_MapsBlacklistView__showMapConfirmDialog", 
    "_MapsBlacklistView__update", 
    "_MapsBlacklistView__updateAvailableMaps", 
    "_MapsBlacklistView__updateDisabledMaps", 
    "_MapsBlacklistView__updateMainData", 
    "_MapsBlacklistView__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_initialize", 
    "_onConfigModelUpdated", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__applyFilter

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__getDisabledMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__hasFreeOrExpiredSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__initFilterData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__mapNameToID

- Kind: method
- Signature: (mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mapName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onDestroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onFilterReset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onFilterSelected

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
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

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onMapAddToBlacklist

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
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

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onMapRemoveFromBlacklist

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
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

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onShopOpenPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onShopOpenWotPlus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onWotPlusChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__sendMapChangingRequest

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__sendMapRemovingRequest

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__showMapConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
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

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__updateAvailableMaps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__updateDisabledMaps

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__updateMainData

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._initialize

- Kind: method
- Signature: (self, exitEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exitEvent"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.MapsBlacklistView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.states.MapsBlacklistView"
}

### gui.impl.lobby.maps_blacklist.states.SubScopeTopLayerState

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

### gui.impl.lobby.maps_blacklist.states.SubScopeTopLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.SubScopeTopLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.SubScopeTopLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.states.SubScopeTopLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.impl.lobby.maps_blacklist.states.registerStates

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/states.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.states.registerTransitions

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/states.py", 
    "first_line": 18, 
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

- gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.GuiImplViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistState — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__applyFilter (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__getDisabledMap (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__hasFreeOrExpiredSlots (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__initFilterData (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__mapNameToID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onDestroy (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onFilterReset (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onFilterSelected (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onMapAddToBlacklist (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onMapRemoveFromBlacklist (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onShopOpenPremium (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onShopOpenWotPlus (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onWindowClose (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__onWotPlusChanged (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__sendMapChangingRequest (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__sendMapRemovingRequest (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__showMapConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__update (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__updateAvailableMaps (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__updateDisabledMaps (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._MapsBlacklistView__updateMainData (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._getEvents (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.states.MapsBlacklistView.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.states.MapsBlacklistView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.states.SubScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.SubScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.states.SubScopeTopLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.states — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:05Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 46 relationships.
