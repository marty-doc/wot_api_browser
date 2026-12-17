# gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList runtime API

- Module: gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:32:46Z
- Symbols: 106
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "AutoInvitesRequester", 
    "BattleSessionList", 
    "BattleSessionListMeta", 
    "ChannelCarouselEvent", 
    "DATA_TYPE", 
    "EVENT_BUS_SCOPE", 
    "FocusEvent", 
    "ILobbyContext", 
    "IWebController", 
    "JoinBattleSessionCtx", 
    "LAZY_CHANNEL", 
    "MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_TYPE", 
    "PrebattlesListWindow", 
    "R", 
    "SFViewLoadParams", 
    "TARGET_ID", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "channel_num_gen", 
    "dependency", 
    "events", 
    "formatters", 
    "g_eventBus", 
    "getArenaShortName", 
    "stored_window", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_AutoInvitesRequester__fetchList", 
    "_AutoInvitesRequester__pe_onPrbAutoInvitesChanged", 
    "getItem", 
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IPrbListRequester"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester._AutoInvitesRequester__fetchList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/requester.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester._AutoInvitesRequester__pe_onPrbAutoInvitesChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/requester.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester.getItem

- Kind: method
- Signature: (self, prbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/requester.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/requester.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester.start

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/requester.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/battle_session/legacy/requester.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleSessionList__getClanBattleStartTime", 
    "_BattleSessionList__hideWindow", 
    "_BattleSessionList__onBSListReceived", 
    "_BattleSessionList__requestToJoin", 
    "_BattleSessionList__updateWindowOpenState", 
    "_BattleSessionList__webCtrl", 
    "_dispose", 
    "_populate", 
    "getClientID", 
    "lobbyContext", 
    "onFocusIn", 
    "requestToJoinTeam"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow", 
    "gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__getClanBattleStartTime

- Kind: method
- Signature: (self, battleSession)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleSession"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/BattleSessionList.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__hideWindow

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/BattleSessionList.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__onBSListReceived

- Kind: method
- Signature: (self, sessions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/BattleSessionList.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__requestToJoin

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__updateWindowOpenState

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/BattleSessionList.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._dispose

- Kind: method
- Signature: (window, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "window"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._populate

- Kind: method
- Signature: (window, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "window"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/windows_stored_data.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/BattleSessionList.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/BattleSessionList.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList.requestToJoinTeam

- Kind: method
- Signature: (self, prbID, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prbID", 
      "prbType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/BattleSessionList.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_refreshListS", 
    "getClientID", 
    "requestToJoinTeam"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta.as_refreshListS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionListMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionListMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta.requestToJoinTeam

- Kind: method
- Signature: (self, prbID, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prbID", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleSessionListMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ChannelCarouselEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLOSE_ALL_EXCEPT_CURRENT", 
    "CLOSE_BUTTON_CLICK", 
    "MINIMIZE_ALL_CHANNELS", 
    "ON_WINDOW_CHANGE_FOCUS", 
    "ON_WINDOW_CHANGE_OPEN_STATE", 
    "OPEN_BUTTON_CLICK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.DATA_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CAROUSEL_WINDOW", 
    "CHANNEL_WINDOW", 
    "RANGE", 
    "UNIQUE_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.FocusEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "COMPONENT_FOCUSED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.JoinBattleSessionCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.LAZY_CHANNEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "LAST_STAND_GLOBAL_CHANNEL", 
    "LAST_STAND_GLOBAL_CHANNEL_EASY", 
    "LAST_STAND_GLOBAL_CHANNEL_HARD", 
    "LAST_STAND_GLOBAL_CHANNEL_MEDIUM", 
    "SPECIAL_BATTLES", 
    "XMPP_COMMON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CHANNEL_CAROUSEL_ITEM_TYPE_MESSENGER", 
    "CHANNEL_CAROUSEL_ITEM_TYPE_PREBATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PREBATTLE_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "chat", 
    "onWindowClose", 
    "onWindowMinimize"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattlesListWindow.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattlesListWindow.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow.chat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattlesListWindow.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow.onWindowMinimize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattlesListWindow.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.SFViewLoadParams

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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.TARGET_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "CHANNEL_CAROUSEL", 
    "CHAT_MANAGEMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.getArenaShortName

- Kind: function
- Signature: (arenaTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.stored_window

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester._AutoInvitesRequester__fetchList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester._AutoInvitesRequester__pe_onPrbAutoInvitesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester.getItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester.request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.AutoInvitesRequester — INHERITS → gui.prb_control.entities.base.requester.IPrbListRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta.as_refreshListS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta.getClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta.requestToJoinTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionListMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__getClanBattleStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__hideWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__onBSListReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__requestToJoin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._BattleSessionList__updateWindowOpenState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList.getClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList.requestToJoinTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList — INHERITS → gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.BattleSessionList — INHERITS → gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ChannelCarouselEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.DATA_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.FocusEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getAccountProfile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getClanCommonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.getWebRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.isLoggedOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.login (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.onStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.requestUsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.resyncLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.JoinBattleSessionCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.LAZY_CHANNEL — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PREBATTLE_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow.chat (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.PrebattlesListWindow — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.SFViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.TARGET_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList.stored_window — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList — IMPORTS → gui.prb_control.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList — IMPORTS → messenger.ext.channel_num_gen (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionList — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:32:46Z | runtime_introspection | Read-only REPL inventory: 106 symbols and 110 relationships.
