# gui.impl.lobby.hangar.easy_tank_equip_state runtime API

- Module: gui.impl.lobby.hangar.easy_tank_equip_state
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:03Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.easy_tank_equip_state

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "EASY_TANK_EQUIP_SOUND_SPACE", 
    "EasyTankEquipStatePrototype", 
    "EventsHandler", 
    "LobbyState", 
    "LobbyStateDescription", 
    "R", 
    "ViewSoundExtension", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "g_currentVehicle", 
    "generateEasyTankEquipStates", 
    "logging", 
    "typing"
  ]
}

### gui.impl.lobby.hangar.easy_tank_equip_state.EASY_TANK_EQUIP_SOUND_SPACE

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
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype._EasyTankEquipStatePrototype__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._LobbyState__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._LobbyState__shouldDisposeView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._LobbyState__subscribeToWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.addGuardTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.makeTransition

- Kind: method
- Signature: (self, transitionType, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.parentOf

- Kind: method
- Signature: (cls, childStateCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.LobbyStateDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension.destroySoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension.initSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension.startSoundSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension"
}

### gui.impl.lobby.hangar.easy_tank_equip_state._logger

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

### gui.impl.lobby.hangar.easy_tank_equip_state.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.impl.lobby.hangar.easy_tank_equip_state.generateEasyTankEquipStates

- Kind: function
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

- gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype._EasyTankEquipStatePrototype__onVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype._onExited (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.compareParams (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.getMachine (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.goBack (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.goTo (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.makeTransition (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.parentOf (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.registerStates (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.LobbyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension.destroySoundManager (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension.initSoundManager (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension — DECLARES_METHOD → gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension.startSoundSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension — DECLARES_PROPERTY → gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension.soundManager (Runtime property descriptor)
- gui.impl.lobby.hangar.easy_tank_equip_state.ViewSoundExtension — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.easy_tank_equip_state — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.easy_tank_equip_state — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.hangar.easy_tank_equip_state — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.hangar.easy_tank_equip_state — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.hangar.easy_tank_equip_state — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.easy_tank_equip_state — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:08Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 48 relationships.
