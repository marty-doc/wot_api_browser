# gui.impl.lobby.hangar.base.proto_states runtime API

- Module: gui.impl.lobby.hangar.base.proto_states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:02Z
- Symbols: 181
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.base.proto_states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ALL_VEHICLES_SOUND_SPACE", 
    "AsyncReturn", 
    "BrokenPromiseError", 
    "ConditionalTransition", 
    "EVENT_BUS_SCOPE", 
    "EasyTankEquipStatePrototype", 
    "EventsHandler", 
    "ILoadoutController", 
    "ILobbyContext", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "LobbyStateMachine", 
    "R", 
    "SFViewLobbyState", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "TopScopeTopLayerState", 
    "TransitionType", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "ViewSoundExtension", 
    "WeakMethodProxy", 
    "_AllVehiclesStatePrototype", 
    "_ConsumablesLoadoutStatePrototype", 
    "_DefaultHangarStatePrototype", 
    "_EquipmentLoadoutStatePrototype", 
    "_HangarStatePrototype", 
    "_InstructionsLoadoutStatePrototype", 
    "_LoadoutConfirmStatePrototype", 
    "_LoadoutSectionStatePrototype", 
    "_LoadoutStatePrototype", 
    "_ShellsLoadoutStatePrototype", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "await_callback", 
    "backport", 
    "dependency", 
    "events", 
    "generateBasicHangarStateClasses", 
    "generateBasicLoadoutStateClasses", 
    "generateEasyTankEquipStates", 
    "logging", 
    "playEnterTankSetupView", 
    "playExitTankSetupView", 
    "typing", 
    "updateInteractor", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.hangar.base.proto_states.ALL_VEHICLES_SOUND_SPACE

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

### gui.impl.lobby.hangar.base.proto_states.AsyncReturn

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

### gui.impl.lobby.hangar.base.proto_states.BrokenPromiseError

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

### gui.impl.lobby.hangar.base.proto_states.ConditionalTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Node__counter", 
    "execute"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.NavigationTransition"
  ]
}

### gui.impl.lobby.hangar.base.proto_states.ConditionalTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ConditionalTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/transitions.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.EVENT_BUS_SCOPE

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

### gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_EasyTankEquipStatePrototype__onVehicleChanged", 
    "_EasyTankEquipStatePrototype__soundExtension", 
    "_getEvents", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype._EasyTankEquipStatePrototype__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/easy_tank_equip_state.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/easy_tank_equip_state.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/easy_tank_equip_state.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/easy_tank_equip_state.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/easy_tank_equip_state.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/easy_tank_equip_state.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.EventsHandler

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

### gui.impl.lobby.hangar.base.proto_states.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EventsHandler", 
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

### gui.impl.lobby.hangar.base.proto_states.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EventsHandler", 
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

### gui.impl.lobby.hangar.base.proto_states.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EventsHandler", 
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

### gui.impl.lobby.hangar.base.proto_states.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EventsHandler", 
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

### gui.impl.lobby.hangar.base.proto_states.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EventsHandler", 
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

### gui.impl.lobby.hangar.base.proto_states.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.EventsHandler", 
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

### gui.impl.lobby.hangar.base.proto_states.ILoadoutController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clearInteractor", 
    "interactor", 
    "onInteractorUpdated", 
    "onResetItem", 
    "onSlotSelected", 
    "onSpecializationSelect", 
    "onUpdateFromItem", 
    "setInteractor"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.base.proto_states.ILoadoutController.clearInteractor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILoadoutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.ILoadoutController.interactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILoadoutController"
}

### gui.impl.lobby.hangar.base.proto_states.ILoadoutController.setInteractor

- Kind: method
- Signature: (self, interactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILoadoutController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "interactor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext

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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext"
}

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ILobbyContext", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState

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

### gui.impl.lobby.hangar.base.proto_states.LobbyState._LobbyState__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState._LobbyState__shouldDisposeView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState._LobbyState__subscribeToWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState.addGuardTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState.goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState.makeTransition

- Kind: method
- Signature: (self, transitionType, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState.parentOf

- Kind: method
- Signature: (cls, childStateCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyState", 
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

### gui.impl.lobby.hangar.base.proto_states.LobbyStateDescription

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

### gui.impl.lobby.hangar.base.proto_states.LobbyStateFlags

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

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_LobbyStateMachine__findPreviousVisibleState", 
    "_LobbyStateMachine__findRelevantTransition", 
    "_LobbyStateMachine__getBackNavigationTargetAndParams", 
    "_LobbyStateMachine__sortNavigationQueue", 
    "_LobbyStateMachine__updateVisibleRoute", 
    "_Node__counter", 
    "_getListeners", 
    "_process", 
    "addHistoryRemovableStateSelector", 
    "addNavigationTransitionFromParent", 
    "addState", 
    "addStateConfigurator", 
    "addTransitionConfigurator", 
    "backNavigationDescription", 
    "configure", 
    "findOwningSubtree", 
    "getEmptyStateInSubtreeOf", 
    "getNonEmptyEnteredStates", 
    "getRelatedView", 
    "getStateByCls", 
    "getStateByID", 
    "getStateByViewKey", 
    "getStateFromView", 
    "getUntrackedStateFor", 
    "post", 
    "removeSubtreePrefix", 
    "start", 
    "stop", 
    "visibleRouteInfo", 
    "visibleState"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__findRelevantTransition

- Kind: method
- Signature: (self, transitions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "transitions"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentVisibleState", 
      "peekOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._process

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitions", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addHistoryRemovableStateSelector

- Kind: method
- Signature: (self, selector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addNavigationTransitionFromParent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "transitionType", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "TransitionType.INTERNAL", 
      "False"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addStateConfigurator

- Kind: method
- Signature: (self, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addTransitionConfigurator

- Kind: method
- Signature: (self, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.backNavigationDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.findOwningSubtree

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getEmptyStateInSubtreeOf

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getNonEmptyEnteredStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "predicate", 
      "onlyLeaves", 
      "withNavigationDescription"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getRelatedView

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getStateByCls

- Kind: method
- Signature: (self, cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getStateByID

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getStateByViewKey

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81951, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getStateFromView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getUntrackedStateFor

- Kind: method
- Signature: (self, scope, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "scope", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.removeSubtreePrefix

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doValidate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.visibleRouteInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

### gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.visibleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine"
}

### gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.StateFlags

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

### gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState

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

### gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState", 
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

### gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState", 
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

### gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState", 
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

### gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState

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

### gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState", 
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

### gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState", 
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

### gui.impl.lobby.hangar.base.proto_states.TransitionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.hangar.base.proto_states.VIEW_ALIAS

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

### gui.impl.lobby.hangar.base.proto_states.ViewKey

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

### gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension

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

### gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension.destroySoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension", 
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

### gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension.initSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension", 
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

### gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension"
}

### gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension.startSoundSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension", 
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

### gui.impl.lobby.hangar.base.proto_states.WeakMethodProxy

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

### gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_AllVehiclesStatePrototype__soundExtension", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype.isStateReachable

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_onEntered", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype.isStateReachable

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "VIEW_KEY"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype.isStateReachable

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LoadoutConfirmStatePrototype__forwardEvent", 
    "_LoadoutConfirmStatePrototype__loadoutController", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "waitForResult"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype._onEntered

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype", 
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

### gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype.waitForResult

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype", 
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

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_LoadoutSectionStatePrototype__RESTRICTED_EVENTS", 
    "_LoadoutSectionStatePrototype__confirmatorWrapper", 
    "_LoadoutSectionStatePrototype__handleRestrictedEvent", 
    "_LoadoutSectionStatePrototype__loadoutController", 
    "_LoadoutSectionStatePrototype__lobbyContext", 
    "_getConfirmationState", 
    "_getRestrictions", 
    "_interactorConfirm", 
    "_onEntered", 
    "_onExited", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._LoadoutSectionStatePrototype__confirmatorWrapper

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype", 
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

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._LoadoutSectionStatePrototype__handleRestrictedEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype", 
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

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._getConfirmationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._interactorConfirm

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LoadoutStatePrototype__loadoutController", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype._onExited

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype", 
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

### gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getNavigationDescription", 
    "isStateReachable"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype.isStateReachable

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states._logger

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

### gui.impl.lobby.hangar.base.proto_states.await_callback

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

### gui.impl.lobby.hangar.base.proto_states.generateBasicHangarStateClasses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "parentStateCls", 
      "hangarResource", 
      "hangarPrototypeCls", 
      "defaultHangarPrototypeCls", 
      "allVehiclesPrototypeCls", 
      "easyTankEquipPrototypeCls"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.generateBasicLoadoutStateClasses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "parentHangarStateCls", 
      "loadoutResource", 
      "loadoutStatePrototypeCls", 
      "confirmStatePrototypeCls", 
      "sectionStatePrototypeCls", 
      "shellsStatePrototypeCls", 
      "equipmentStatePrototypeCls", 
      "instructionsStatePrototypeCls", 
      "consumablesStatePrototypeCls"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.generateEasyTankEquipStates

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "hangarStateCls", 
      "easyTankEquipStateProtoCls"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/easy_tank_equip_state.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.playEnterTankSetupView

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
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_sounds.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.playExitTankSetupView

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
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_sounds.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.base.proto_states.updateInteractor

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

### gui.impl.lobby.hangar.base.proto_states.wg_async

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

### gui.impl.lobby.hangar.base.proto_states.wg_await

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

- gui.impl.lobby.hangar.base.proto_states.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.ConditionalTransition — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ConditionalTransition.execute (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ConditionalTransition — INHERITS → gui.lobby_state_machine.transitions.NavigationTransition (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype._EasyTankEquipStatePrototype__onVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.EasyTankEquipStatePrototype — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.ILoadoutController — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILoadoutController.clearInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILoadoutController — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILoadoutController.setInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILoadoutController — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.proto_states.ILoadoutController.interactor (Runtime property descriptor)
- gui.impl.lobby.hangar.base.proto_states.ILoadoutController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.proto_states.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.hangar.base.proto_states.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateFlags — INHERITS → frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__findRelevantTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine._process (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addHistoryRemovableStateSelector (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addNavigationTransitionFromParent (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addState (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addStateConfigurator (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.addTransitionConfigurator (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.configure (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.findOwningSubtree (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getEmptyStateInSubtreeOf (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getNonEmptyEnteredStates (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getRelatedView (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getStateByCls (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getStateByID (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getStateByViewKey (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getStateFromView (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.getUntrackedStateFor (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.post (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.removeSubtreePrefix (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.start (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.stop (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.backNavigationDescription (Runtime property descriptor)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.visibleRouteInfo (Runtime property descriptor)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine.visibleState (Runtime property descriptor)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — INHERITS → frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.LobbyStateMachine — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState.compareParams (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState.getMachine (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState.goBack (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState.goTo (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState.makeTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState.parentOf (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.LobbyState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.LobbyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.SFViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.TopScopeTopLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.TransitionType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension.destroySoundManager (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension.initSoundManager (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension.startSoundSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension.soundManager (Runtime property descriptor)
- gui.impl.lobby.hangar.base.proto_states.ViewSoundExtension — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._AllVehiclesStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._InstructionsLoadoutStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype.waitForResult (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._LoadoutSectionStatePrototype__confirmatorWrapper (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._LoadoutSectionStatePrototype__handleRestrictedEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._getConfirmationState (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._interactorConfirm (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype.serializeParams (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype.isStateReachable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.base.proto_states — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.base.proto_states — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.hangar.base.proto_states — IMPORTS → adisp (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.proto_states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.proto_states — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.proto_states — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.proto_states — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.base.proto_states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:02Z | runtime_introspection | Read-only REPL inventory: 181 symbols and 180 relationships.
