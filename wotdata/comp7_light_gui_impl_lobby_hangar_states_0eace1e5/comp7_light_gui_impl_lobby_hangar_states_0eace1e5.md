# comp7_light.gui.impl.lobby.hangar.states runtime API

- Module: comp7_light.gui.impl.lobby.hangar.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:35Z
- Symbols: 154
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.hangar.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "COMP7_LIGHT_HANGAR_ALIASES", 
    "Comp7LightAllVehiclesState", 
    "Comp7LightEasyTankEquipState", 
    "Comp7LightEquipmentLoadoutState", 
    "Comp7LightHangarState", 
    "Comp7LightIntroScreen", 
    "Comp7LightIntroState", 
    "Comp7LightLoadoutState", 
    "Comp7LightModeState", 
    "Comp7LightNoVehiclesScreen", 
    "Comp7LightNoVehiclesState", 
    "Comp7LightPrimeTimeState", 
    "Comp7LightProgressionState", 
    "Comp7LightRootHangarState", 
    "Comp7LightShellsLoadoutState", 
    "EasyTankEquipState", 
    "GuiImplViewLobbyState", 
    "HangarState", 
    "HijackTransition", 
    "IAppLoader", 
    "IComp7LightController", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "ProgressionMainView", 
    "R", 
    "SFViewLobbyState", 
    "ScopeTemplates", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "ViewKey", 
    "WeakMethodProxy", 
    "_", 
    "_Comp7LightLoadoutConfirmStatePrototype", 
    "_LoadoutConfirmStatePrototype", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "generateBasicLoadoutStateClasses", 
    "generateEasyTankEquipStates", 
    "logging", 
    "registerStates", 
    "registerTransitions", 
    "showComp7LightInfoPage", 
    "typing"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.COMP7_LIGHT_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7_LIGHT_BATTLE_RESULTS", 
    "COMP7_LIGHT_LOBBY_HANGAR", 
    "COMP7_LIGHT_PRIME_TIME_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightEasyTankEquipState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightEquipmentLoadoutState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Comp7LightHangarState__appLoader", 
    "_Comp7LightHangarState__getView", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState._Comp7LightHangarState__getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7LightIntroScreen__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_modeController", 
    "_modelClazz", 
    "_onLoaded", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_yearStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._calendarDayTooltipID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._modelClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._onLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._seasonNameClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._yearStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroState"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Comp7LightModeState__comp7LightController", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_hijackTransitionCondition", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState._hijackTransitionCondition

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7LightNoVehiclesScreen__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_errorReasonClazz", 
    "_modeController", 
    "_modelClazz", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_yearStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._calendarDayTooltipID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._errorReasonClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._modelClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._seasonNameClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._yearStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesState"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightPrimeTimeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightPrimeTimeState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightPrimeTimeState"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightProgressionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightProgressionState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightProgressionState"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightRootHangarState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightRootHangarState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.Comp7LightRootHangarState"
}

### comp7_light.gui.impl.lobby.hangar.states.Comp7LightShellsLoadoutState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.EasyTankEquipState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._getViewLoadParams

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.HangarState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### comp7_light.gui.impl.lobby.hangar.states.HangarState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.HangarState"
}

### comp7_light.gui.impl.lobby.hangar.states.HangarState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.HangarState"
}

### comp7_light.gui.impl.lobby.hangar.states.HijackTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.GuardTransition"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.HijackTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.HijackTransition"
}

### comp7_light.gui.impl.lobby.hangar.states.HijackTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.HijackTransition"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader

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

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IAppLoader"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState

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

### comp7_light.gui.impl.lobby.hangar.states.LobbyState._LobbyState__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState._LobbyState__shouldDisposeView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState._LobbyState__subscribeToWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.addGuardTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.makeTransition

- Kind: method
- Signature: (self, transitionType, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.parentOf

- Kind: method
- Signature: (cls, childStateCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.LobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.LobbyStateDescription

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

### comp7_light.gui.impl.lobby.hangar.states.LobbyStateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ProgressionMainView__loadersMap", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "currentPresenter", 
    "loadProgression", 
    "switchSubView", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView._ProgressionMainView__loadersMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.currentPresenter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.loadProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.switchSubView

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

### comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView"
}

### comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState"
}

### comp7_light.gui.impl.lobby.hangar.states.StateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

### comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

### comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

### comp7_light.gui.impl.lobby.hangar.states.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states._

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states._Comp7LightLoadoutConfirmStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype"
  ]
}

### comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

### comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onEntered

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

### comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

### comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

### comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.waitForResult

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

### comp7_light.gui.impl.lobby.hangar.states._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### comp7_light.gui.impl.lobby.hangar.states.generateBasicLoadoutStateClasses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.hangar.states.generateEasyTankEquipStates

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.hangar.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.hangar.states.registerTransitions

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.hangar.states.showComp7LightInfoPage

- Kind: function
- Signature: ()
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

- comp7_light.gui.impl.lobby.hangar.states.COMP7_LIGHT_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightAllVehiclesState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightEasyTankEquipState — INHERITS → gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightEquipmentLoadoutState — INHERITS → gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightEquipmentLoadoutState — INHERITS → gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState._Comp7LightHangarState__getView (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightHangarState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._onLoaded (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._modelClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._seasonNameClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._seasonStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen._yearStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroScreen — INHERITS → comp7_core.gui.impl.lobby.intro_screen.IntroScreen (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroState.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightIntroState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightLoadoutState — INHERITS → gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState._hijackTransitionCondition (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightModeState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._errorReasonClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._modelClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._seasonNameClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._seasonStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen._yearStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesScreen — INHERITS → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesState.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightNoVehiclesState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightPrimeTimeState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.Comp7LightPrimeTimeState.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightPrimeTimeState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightProgressionState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.Comp7LightProgressionState.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightProgressionState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightRootHangarState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.Comp7LightRootHangarState._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightRootHangarState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightShellsLoadoutState — INHERITS → gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.Comp7LightShellsLoadoutState — INHERITS → gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.EasyTankEquipState — INHERITS → gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.GuiImplViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.HangarState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.HangarState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.HangarState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.HangarState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.HangarState — INHERITS → gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.HijackTransition — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.HijackTransition.execute (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.HijackTransition — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.HijackTransition.getPriority (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.HijackTransition — INHERITS → gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.attachCursor (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.changeSpace (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.createBattle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.createLobby (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.destroyBattle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.destroyLobby (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.detachCursor (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getApp (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getAppStateID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getDefBattleApp (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getSpaceID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.getWaitingWorker (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.handleKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.showLobby (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.switchAccountEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IAppLoader.syncCursor (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.LobbyStateFlags — INHERITS → frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState.addGuardTransition (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState.compareParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState.getMachine (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState.getViewKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState.goBack (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState.goTo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState.makeTransition (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState.parentOf (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.LobbyState.serializeParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.LobbyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.loadProgression (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.switchSubView (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView._ProgressionMainView__loadersMap (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.currentPresenter (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.states.ProgressionMainView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.SFViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states._Comp7LightLoadoutConfirmStatePrototype — INHERITS → gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onExited (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.waitForResult (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states._ — INHERITS → gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states._ — INHERITS → gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.states — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.hangar.states — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.hangar.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.hangar.states — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.hangar.states — IMPORTS → logging (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.hangar.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:44Z | runtime_introspection | Read-only REPL inventory: 154 symbols and 157 relationships.
