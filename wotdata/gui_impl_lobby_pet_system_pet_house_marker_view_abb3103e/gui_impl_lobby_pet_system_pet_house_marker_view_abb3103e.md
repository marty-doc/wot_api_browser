# gui.impl.lobby.pet_system.pet_house_marker_view runtime API

- Module: gui.impl.lobby.pet_system.pet_house_marker_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:51Z
- Symbols: 220
- Resources: 0

## Runtime symbols

### gui.impl.lobby.pet_system.pet_house_marker_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BaseStateObserver", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "HangarMarkerStatesObserver", 
    "IGuiLoader", 
    "ILobbyContext", 
    "IPetSystemController", 
    "ISettingsCore", 
    "LobbyStateFlags", 
    "MapsTrainingEntity", 
    "PREBATTLE_ALIASES", 
    "PetHangarMarkerView", 
    "PetHouseMarkerModel", 
    "PetHouseMarkerView", 
    "PetItem", 
    "PetUISettings", 
    "R", 
    "SFWindow", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowLayer", 
    "WindowStatus", 
    "dependency", 
    "events_constants", 
    "g_prbLoader", 
    "getLobbyStateMachine", 
    "pet_constants"
  ]
}

### gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.EVENT_BUS_SCOPE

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

### gui.impl.lobby.pet_system.pet_house_marker_view.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.impl.lobby.pet_system.pet_house_marker_view.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "currentState", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver.currentState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/pet_house_marker_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/pet_house_marker_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/pet_house_marker_view.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader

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

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext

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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.addPetDev

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "synergyPoints", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.buyPet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.canInteractInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.changePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.checkBonusCapsForPetBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.commandSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getActiveEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getActivePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getAvailableBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getAvailableNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetEventConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetIDInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetSynergyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetsPromoConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getUnlockedAndPromoPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getUnlockedPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.haveActivePromotion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isFirstClickEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isInEventFullscreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isInStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isPetInHangarPromoting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.onStorageEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.onStorageExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.petInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.petProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.selectActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.selectPetName

- Kind: method
- Signature: (self, petID, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "petID", 
      "nameID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.selectPetStateBehavior

- Kind: method
- Signature: (self, stateBehavior)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateBehavior"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.sendFirstClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.showEventView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFullScreen"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.storageProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.LobbyStateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "getPermissions", 
    "init", 
    "leave", 
    "mapsTrainingController"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._isNeedToShowSystemMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pID"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/maps_training/pre_queue/entity.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PREBATTLE_ALIASES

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

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_PetHangarMarkerView__ACTIVE_WINDOW_STATUSES", 
    "_PetHangarMarkerView__ALIASES_WITHOUT_MARKERS", 
    "_PetHangarMarkerView__LAYERS_WITHOUT_MARKERS", 
    "_PetHangarMarkerView__guiLoader", 
    "_PetHangarMarkerView__onWindowStatusChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canShowMarkers", 
    "_finalize", 
    "_onLoading", 
    "_setMarkerVisible", 
    "_settingsCore", 
    "_updateMarkerVisibility"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._PetHangarMarkerView__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "newStatus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/pet_house_marker_view.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._canShowMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/pet_house_marker_view.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/pet_house_marker_view.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/pet_house_marker_view.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._setMarkerVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/pet_house_marker_view.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._updateMarkerVisibility

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/pet_house_marker_view.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getHasUpdate", 
    "getIsVisible", 
    "getPetNameID", 
    "setHasUpdate", 
    "setIsVisible", 
    "setPetNameID"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/pet_house_marker_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.getHasUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/pet_house_marker_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.getIsVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/pet_house_marker_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.getPetNameID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/pet_house_marker_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.setHasUpdate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/pet_house_marker_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.setIsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/pet_house_marker_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.setPetNameID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/pet_house_marker_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PetHouseMarkerView__lobbyContext", 
    "_PetHouseMarkerView__onServerSettingsChanged", 
    "_PetHouseMarkerView__petController", 
    "_PetHouseMarkerView__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "_setMarkerVisible", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView"
  ]
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._PetHouseMarkerView__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/pet_house_marker_view.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._PetHouseMarkerView__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 7, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/pet_house_marker_view.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/pet_house_marker_view.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/pet_house_marker_view.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/pet_house_marker_view.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._setMarkerVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/pet_house_marker_view.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getActivePetID", 
    "getCurrentNameId", 
    "getDefaultNameId", 
    "getIsDefaultNameLocked", 
    "getPetBreed", 
    "getPetName", 
    "getPetType", 
    "getPetsConfig", 
    "lobbyContext", 
    "petController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getActivePetID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_item_helper.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getCurrentNameId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petId"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/pet_item_helper.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getDefaultNameId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petId"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/pet_item_helper.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getIsDefaultNameLocked

- Kind: method
- Signature: (cls, petId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_item_helper.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getPetBreed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petId"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/pet_item_helper.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getPetName

- Kind: method
- Signature: (cls, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nameID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_item_helper.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getPetType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petId"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/pet_item_helper.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getPetsConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_item_helper.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getSetting", 
    "_setSetting", 
    "addSeenPromoPetID", 
    "getLastSeenSynergyLevel", 
    "getSeenInStoragePetIDs", 
    "getSeenPetNameIDs", 
    "getSeenPromoPetIDs", 
    "setLastSeenSynergyLevel", 
    "setSeenInStoragePetIDs", 
    "setSeenPetNameIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings._getSetting

- Kind: method
- Signature: (cls, settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "settingName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings._setSetting

- Kind: method
- Signature: (cls, settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "settingName", 
      "settingValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.addSeenPromoPetID

- Kind: method
- Signature: (cls, seenPetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "seenPetID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.getLastSeenSynergyLevel

- Kind: method
- Signature: (cls, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.getSeenInStoragePetIDs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.getSeenPetNameIDs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.getSeenPromoPetIDs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.setLastSeenSynergyLevel

- Kind: method
- Signature: (cls, petID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "petID", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.setSeenInStoragePetIDs

- Kind: method
- Signature: (cls, seenPetIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "seenPetIDs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.setSeenPetNameIDs

- Kind: method
- Signature: (cls, seenPetNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "seenPetNames"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_SFWindow__fireEvent", 
    "_SFWindow__guiLoader", 
    "_SFWindow__loadParams", 
    "_SFWindow__onViewDispose", 
    "_SFWindow__scope", 
    "_SFWindow__view", 
    "_finalize", 
    "args", 
    "content", 
    "getName", 
    "isParamsEqual", 
    "kwargs", 
    "load", 
    "loadParams", 
    "onContentLoaded", 
    "setContent", 
    "setViewLoaded", 
    "showingStatus", 
    "wait", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow._SFWindow__onViewDispose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.isParamsEqual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "loadParams", 
      "scope", 
      "fireEvent"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "0", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.loadParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.setContent

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.setViewLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.VIEW_ALIAS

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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewFlags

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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewFlags", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl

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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings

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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings", 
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

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings"
}

### gui.impl.lobby.pet_system.pet_house_marker_view.WindowLayer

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

### gui.impl.lobby.pet_system.pet_house_marker_view.WindowStatus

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

### gui.impl.lobby.pet_system.pet_house_marker_view.getLobbyStateMachine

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.Event — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.Event.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver.onExitState (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver.currentState (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.HangarMarkerStatesObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.buyPet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.changePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.showEventView (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.commandSender (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.petProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.requester (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.IPetSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.LobbyStateFlags — INHERITS → frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._createActionsValidator (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._doDequeue (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._doQueue (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._exitFromQueueUI (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._goToQueueUI (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity.doSelectAction (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity.getPermissions (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity.init (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity.leave (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.MapsTrainingEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.PREBATTLE_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._PetHangarMarkerView__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._canShowMarkers (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._setMarkerVisible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView._updateMarkerVisibility (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel._initialize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.getHasUpdate (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.getIsVisible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.getPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.setHasUpdate (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.setIsVisible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel.setPetNameID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._PetHouseMarkerView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._PetHouseMarkerView__update (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._getListeners (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView._setMarkerVisible (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView.viewModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetHouseMarkerView — INHERITS → gui.impl.lobby.pet_system.pet_house_marker_view.PetHangarMarkerView (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getActivePetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getCurrentNameId (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getDefaultNameId (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getIsDefaultNameLocked (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getPetBreed (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getPetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getPetType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetItem.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings._getSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings._setSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.addSeenPromoPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.getLastSeenSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.getSeenInStoragePetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.getSeenPetNameIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.getSeenPromoPetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.setLastSeenSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.setSeenInStoragePetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings.setSeenPetNameIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.PetUISettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow._SFWindow__onViewDispose (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.getName (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.isParamsEqual (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.load (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.setContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.setViewLoaded (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.wait (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.content (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.loadParams (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.showingStatus (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow.windowStatus (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.SFWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.pet_system.pet_house_marker_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.pet_system.pet_house_marker_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.pet_system.pet_house_marker_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.pet_system.pet_house_marker_view — IMPORTS → pet_system_common.pet_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:51Z | runtime_introspection | Read-only REPL inventory: 220 symbols and 223 relationships.
