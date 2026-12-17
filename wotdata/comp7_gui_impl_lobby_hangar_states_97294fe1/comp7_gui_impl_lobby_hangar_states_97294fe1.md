# comp7.gui.impl.lobby.hangar.states runtime API

- Module: comp7.gui.impl.lobby.hangar.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:22Z
- Symbols: 291
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.hangar.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "COMP7_HANGAR_ALIASES", 
    "Comp7AllVehiclesState", 
    "Comp7EasyTankEquipState", 
    "Comp7EquipmentLoadoutState", 
    "Comp7HangarState", 
    "Comp7IntroScreen", 
    "Comp7IntroState", 
    "Comp7LoadoutState", 
    "Comp7MetaLeaderboardState", 
    "Comp7MetaProgressionState", 
    "Comp7MetaQualificationState", 
    "Comp7MetaRankRewardsState", 
    "Comp7MetaShopState", 
    "Comp7MetaState", 
    "Comp7MetaWeeklyQuestsState", 
    "Comp7MetaYearlyRewardsState", 
    "Comp7MetaYearlyStatisticsState", 
    "Comp7ModeState", 
    "Comp7NoVehiclesScreen", 
    "Comp7NoVehiclesState", 
    "Comp7OLSState", 
    "Comp7PrimeTimeState", 
    "Comp7RootHangarState", 
    "Comp7ShellsLoadoutState", 
    "Comp7StylePreviewState", 
    "Comp7VehiclePreviewState", 
    "Comp7WCIState", 
    "EasyTankEquipState", 
    "GuiImplViewLobbyState", 
    "HangarState", 
    "HijackTransition", 
    "IAppLoader", 
    "IComp7Controller", 
    "IGuiLoader", 
    "IMetaTabState", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "MetaRootView", 
    "MetaRootViews", 
    "OlsView", 
    "R", 
    "SFViewLobbyState", 
    "ScopeTemplates", 
    "ShopState", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "ViewKey", 
    "WciView", 
    "WeakMethodProxy", 
    "_", 
    "_Comp7LoadoutConfirmStatePrototype", 
    "_LoadoutConfirmStatePrototype", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "generateBasicLoadoutStateClasses", 
    "generateEasyTankEquipStates", 
    "logging", 
    "metaStateNavigationButtons", 
    "registerStates", 
    "registerTransitions", 
    "showComp7InfoPage", 
    "showComp7WhatsNewScreen", 
    "showOlsInfoPage", 
    "showWciInfoPage", 
    "typing"
  ]
}

### comp7.gui.impl.lobby.hangar.states.COMP7_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS", 
    "COMP7_CONFIGURABLE_VEHICLE_PREVIEW", 
    "COMP7_LOBBY_HANGAR", 
    "COMP7_OLS_ENTRY_POINT", 
    "COMP7_PRIME_TIME_ALIAS", 
    "COMP7_STYLE_PREVIEW", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_WCI_ENTRY_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7EasyTankEquipState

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
    "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7EquipmentLoadoutState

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
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7HangarState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Comp7HangarState__appLoader", 
    "_Comp7HangarState__getView", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7HangarState._Comp7HangarState__getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7HangarState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7HangarState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7HangarState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_Comp7IntroScreen__comp7Controller", 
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
    "_updateData", 
    "_yearStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._calendarDayTooltipID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen"
}

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen"
}

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._modelClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen"
}

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._onLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_intro_screen.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._seasonNameClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen"
}

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen"
}

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/comp7_intro_screen.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._yearStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen"
}

### comp7.gui.impl.lobby.hangar.states.Comp7IntroState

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

### comp7.gui.impl.lobby.hangar.states.Comp7IntroState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState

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
    "gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "tabId"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState.tabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState"
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState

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
    "registerTransitions", 
    "tabId"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState.tabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState"
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "tabId"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState.tabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState"
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Comp7MetaRankRewardsState__getView", 
    "_Comp7MetaRankRewardsState__guiLoader", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams", 
    "tabId"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState._Comp7MetaRankRewardsState__getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState.tabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState"
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Comp7MetaShopState__getView", 
    "_Comp7MetaShopState__guiLoader", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams", 
    "tabId"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState._Comp7MetaShopState__getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState.tabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState"
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Comp7MetaState__comp7Controller", 
    "_Comp7MetaState__onQualificationUpdated", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_hijackQualificationCondition", 
    "_onEntered", 
    "_onExited", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaState._Comp7MetaState__onQualificationUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaState._hijackQualificationCondition

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "tabId"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState.tabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState"
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "compareParams", 
    "getNavigationDescription", 
    "registerTransitions", 
    "tabId"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "params", 
      "otherParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState.tabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState"
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "tabId"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState.tabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState"
}

### comp7.gui.impl.lobby.hangar.states.Comp7ModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Comp7ModeState__comp7Controller", 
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

### comp7.gui.impl.lobby.hangar.states.Comp7ModeState._hijackTransitionCondition

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7ModeState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7ModeState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7ModeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7ModeState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7ModeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_Comp7NoVehiclesScreen__comp7Controller", 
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

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._calendarDayTooltipID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen"
}

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._errorReasonClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen"
}

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen"
}

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._modelClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen"
}

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._seasonNameClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen"
}

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen"
}

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._yearStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen"
}

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesState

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

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7OLSState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7OLSState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7OLSState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7OLSState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7OLSState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7PrimeTimeState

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
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7PrimeTimeState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7PrimeTimeState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7RootHangarState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### comp7.gui.impl.lobby.hangar.states.Comp7RootHangarState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7RootHangarState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7ShellsLoadoutState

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
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState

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
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7VehiclePreviewState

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
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7VehiclePreviewState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7VehiclePreviewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7WCIState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### comp7.gui.impl.lobby.hangar.states.Comp7WCIState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7WCIState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.Comp7WCIState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7WCIState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.EasyTankEquipState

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
    "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
  ]
}

### comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState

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

### comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._getViewLoadParams

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.HangarState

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

### comp7.gui.impl.lobby.hangar.states.HangarState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.HangarState", 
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

### comp7.gui.impl.lobby.hangar.states.HangarState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.HangarState", 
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

### comp7.gui.impl.lobby.hangar.states.HijackTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.GuardTransition"
  ]
}

### comp7.gui.impl.lobby.hangar.states.HijackTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.HijackTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/transitions.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.HijackTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.HijackTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/transitions.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### comp7.gui.impl.lobby.hangar.states.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "retryTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.IGuiLoader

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

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader", 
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

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader", 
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

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

### comp7.gui.impl.lobby.hangar.states.IMetaTabState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "tabId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.hangar.states.IMetaTabState.tabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IMetaTabState"
}

### comp7.gui.impl.lobby.hangar.states.LobbyState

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

### comp7.gui.impl.lobby.hangar.states.LobbyState._LobbyState__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState._LobbyState__shouldDisposeView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState._LobbyState__subscribeToWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState.addGuardTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState.goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState.makeTransition

- Kind: method
- Signature: (self, transitionType, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState.parentOf

- Kind: method
- Signature: (cls, childStateCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.LobbyStateDescription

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

### comp7.gui.impl.lobby.hangar.states.LobbyStateFlags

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

### comp7.gui.impl.lobby.hangar.states.MetaRootView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MetaRootView__addListeners", 
    "_MetaRootView__clearPages", 
    "_MetaRootView__comp7Controller", 
    "_MetaRootView__comp7ShopController", 
    "_MetaRootView__currentPage", 
    "_MetaRootView__guiLoader", 
    "_MetaRootView__initPages", 
    "_MetaRootView__offersProvider", 
    "_MetaRootView__onClose", 
    "_MetaRootView__onLoadingParams", 
    "_MetaRootView__onOfflineStatusUpdated", 
    "_MetaRootView__onScheduleUpdated", 
    "_MetaRootView__onShopDataUpdated", 
    "_MetaRootView__onShopStateChanged", 
    "_MetaRootView__onSideBarTabChanged", 
    "_MetaRootView__onStatusUpdated", 
    "_MetaRootView__onViewStatusChanged", 
    "_MetaRootView__pages", 
    "_MetaRootView__products", 
    "_MetaRootView__removeListeners", 
    "_MetaRootView__tabId", 
    "_MetaRootView__updateTabs", 
    "_MetaRootView__updateWeeklyQuestsClaimRewardsModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createContextMenu", 
    "createToolTip", 
    "createToolTipContent", 
    "getPageById", 
    "isObservingState", 
    "onEnterState", 
    "switchPage", 
    "tabId", 
    "updateTabNotifications", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__clearPages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__currentPage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__initPages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onOfflineStatusUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onScheduleUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onShopDataUpdated

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onShopStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onSideBarTabChanged

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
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

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onStatusUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onViewStatusChanged

- Kind: method
- Signature: (self, viewID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewID", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__updateTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__updateWeeklyQuestsClaimRewardsModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView.getPageById

- Kind: method
- Signature: (self, tabId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView.switchPage

- Kind: method
- Signature: (self, tabId, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabId"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView.tabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView.updateTabNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/meta_view/meta_root_view.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.MetaRootView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

### comp7.gui.impl.lobby.hangar.states.MetaRootViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.hangar.states.OlsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_MATCH_ROUND_TO_MATCH_STAGE", 
    "_TOURNAMENT_TYPE", 
    "_TOURNAMENT_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onGoToTokenStore"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
  ]
}

### comp7.gui.impl.lobby.hangar.states.OlsView._onGoToTokenStore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.OlsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/tournaments/ols_view.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.SFViewLobbyState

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

### comp7.gui.impl.lobby.hangar.states.SFViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.SFViewLobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.SFViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.SFViewLobbyState", 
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

### comp7.gui.impl.lobby.hangar.states.ShopState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### comp7.gui.impl.lobby.hangar.states.ShopState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.ShopState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/states.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.ShopState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.ShopState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/states.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.ShopState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.ShopState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/states.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.ShopState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.ShopState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/states.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.ShopState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.ShopState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/states.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.ShopState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.ShopState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/states.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.StateFlags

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

### comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState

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

### comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState", 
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

### comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState", 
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

### comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState", 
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

### comp7.gui.impl.lobby.hangar.states.ViewKey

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

### comp7.gui.impl.lobby.hangar.states.WciView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_MATCH_ROUND_TO_MATCH_STAGE", 
    "_TOURNAMENT_TYPE", 
    "_TOURNAMENT_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
  ]
}

### comp7.gui.impl.lobby.hangar.states.WeakMethodProxy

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

### comp7.gui.impl.lobby.hangar.states._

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
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype"
  ]
}

### comp7.gui.impl.lobby.hangar.states._Comp7LoadoutConfirmStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype"
  ]
}

### comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype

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

### comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype", 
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

### comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onEntered

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype", 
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

### comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype", 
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

### comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype", 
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

### comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.waitForResult

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype", 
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

### comp7.gui.impl.lobby.hangar.states._logger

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

### comp7.gui.impl.lobby.hangar.states.generateBasicLoadoutStateClasses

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

### comp7.gui.impl.lobby.hangar.states.generateEasyTankEquipStates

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

### comp7.gui.impl.lobby.hangar.states.registerStates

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.registerTransitions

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.showComp7InfoPage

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
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.showComp7WhatsNewScreen

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.lobby.hangar.states.showOlsInfoPage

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
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.hangar.states.showWciInfoPage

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
    "filename": "comp7/scripts/client/comp7/gui/shared/event_dispatcher.py", 
    "first_line": 276, 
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

- comp7.gui.impl.lobby.hangar.states.COMP7_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7EasyTankEquipState — INHERITS → gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7EquipmentLoadoutState — INHERITS → gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7EquipmentLoadoutState — INHERITS → gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7HangarState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7HangarState._Comp7HangarState__getView (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7HangarState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7HangarState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7HangarState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._onLoaded (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._modelClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._seasonNameClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._seasonStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._yearStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen — INHERITS → comp7_core.gui.impl.lobby.intro_screen.IntroScreen (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7IntroState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState — INHERITS → gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState — INHERITS → comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState — INHERITS → comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState — INHERITS → comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState._Comp7MetaRankRewardsState__getView (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState.serializeParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState — INHERITS → comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState._Comp7MetaShopState__getView (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState.serializeParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState — INHERITS → comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaState._Comp7MetaState__onQualificationUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaState._hijackQualificationCondition (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaState._onExited (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState — INHERITS → comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState.compareParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState — INHERITS → comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState — INHERITS → comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7ModeState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7ModeState._hijackTransitionCondition (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7ModeState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7ModeState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7ModeState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7ModeState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7ModeState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._errorReasonClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._modelClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._seasonNameClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._seasonStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._yearStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen — INHERITS → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7OLSState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7OLSState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7OLSState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7OLSState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7OLSState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7PrimeTimeState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7PrimeTimeState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7PrimeTimeState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7RootHangarState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7RootHangarState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7RootHangarState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7ShellsLoadoutState — INHERITS → gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7ShellsLoadoutState — INHERITS → gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState._onExited (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState.serializeParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7VehiclePreviewState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7VehiclePreviewState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7VehiclePreviewState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7WCIState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7WCIState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7WCIState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.Comp7WCIState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7WCIState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.EasyTankEquipState — INHERITS → gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.HangarState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.HangarState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.HangarState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.HangarState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.HangarState — INHERITS → gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.HijackTransition — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.HijackTransition.execute (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.HijackTransition — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.HijackTransition.getPriority (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.HijackTransition — INHERITS → gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.attachCursor (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.changeSpace (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.createBattle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.createLobby (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.destroyBattle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.destroyLobby (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.detachCursor (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.getApp (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.getAppStateID (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.getDefBattleApp (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.getSpaceID (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.getWaitingWorker (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.handleKey (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.init (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.showLobby (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.switchAccountEntity (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IAppLoader.syncCursor (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IGuiLoader.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.IGuiLoader.init (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IGuiLoader.entitiesFactory (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IGuiLoader.formatters (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IGuiLoader.layoutManager (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IGuiLoader.resourceManager (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IGuiLoader.scale (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IGuiLoader.systemLocale (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IGuiLoader.tutorial (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IGuiLoader.uiLogger (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IGuiLoader.windowsManager (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.IMetaTabState — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.IMetaTabState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IMetaTabState — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.LobbyStateFlags — INHERITS → frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState.addGuardTransition (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState.compareParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState.getMachine (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState.getViewKey (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState.goBack (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState.goTo (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState.makeTransition (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState.parentOf (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.LobbyState.serializeParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.MetaRootViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__clearPages (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__initPages (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onOfflineStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onScheduleUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onShopDataUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onShopStateChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onSideBarTabChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onViewStatusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__updateTabs (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__updateWeeklyQuestsClaimRewardsModel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView.getPageById (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView.isObservingState (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView.onEnterState (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView.switchPage (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.MetaRootView.updateTabNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__currentPage (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.MetaRootView.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — DECLARES_PROPERTY → comp7.gui.impl.lobby.hangar.states.MetaRootView.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.MetaRootView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.OlsView — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.OlsView._onGoToTokenStore (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.OlsView — INHERITS → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.SFViewLobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.SFViewLobbyState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.SFViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.ShopState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.ShopState._getViewLoadCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.ShopState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.ShopState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.ShopState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.ShopState._onExited (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.ShopState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.ShopState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.ShopState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.ShopState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.ShopState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.ShopState.serializeParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.ShopState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.WciView — INHERITS → comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states._Comp7LoadoutConfirmStatePrototype — INHERITS → gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onExited (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.waitForResult (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states._ — INHERITS → gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states._ — INHERITS → gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.hangar.states — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- comp7.gui.impl.lobby.hangar.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.gui.impl.lobby.hangar.states — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.hangar.states — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.hangar.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:22Z | runtime_introspection | Read-only REPL inventory: 291 symbols and 300 relationships.
