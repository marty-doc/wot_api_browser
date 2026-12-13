# frontline.gui.impl.lobby.states runtime API

- Module: frontline.gui.impl.lobby.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:33Z
- Symbols: 305
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "EditFrontlinePlaylistsState", 
    "FrontlineAllVehiclesState", 
    "FrontlineBattleAbilitiesLoadoutState", 
    "FrontlineConst", 
    "FrontlineHangarAliases", 
    "FrontlineHangarState", 
    "FrontlineLoadoutSectionState", 
    "FrontlineLoadoutState", 
    "FrontlineLoadoutStateBase", 
    "FrontlineModeState", 
    "FrontlinePostBattleResultsState", 
    "FrontlineRootHangarState", 
    "FrontlineShellsLoadoutState", 
    "FrontlineStateIDs", 
    "GuiImplViewLobbyState", 
    "HangarState", 
    "HijackTransition", 
    "IAppLoader", 
    "IBattleResultsService", 
    "IEpicBattleMetaGameController", 
    "IHangarSpace", 
    "ILoadoutController", 
    "InfoPageScrollToSection", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "PostBattleResultsStateMixin", 
    "PostBattleTab", 
    "ProgressionScreenState", 
    "ProgressionScreenView", 
    "R", 
    "SFViewLobbyState", 
    "ScopeTemplates", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "SystemMessages", 
    "TransitionType", 
    "ViewKey", 
    "WeakMethodProxy", 
    "_", 
    "_BattleAbilitiesLoadoutStatePrototype", 
    "_FinancialReportTab", 
    "_FlLoadoutConfirmStatePrototype", 
    "_LoadoutConfirmStatePrototype", 
    "_OverviewTab", 
    "_TeamScoreTab", 
    "absolute_import", 
    "backport", 
    "becomeNonPlayerState", 
    "dependency", 
    "generateBasicLoadoutStateClasses", 
    "getViewName", 
    "playlists", 
    "prbDispatcherProperty", 
    "registerStates", 
    "registerTransitions", 
    "showFrontlineInfoWindow", 
    "typing"
  ]
}

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._EditVehiclePlaylistsState__handleRestrictedEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._EditVehiclePlaylistsState__handleSwitchEnableFeature

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._EditVehiclePlaylistsState__preventTransition

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

### frontline.gui.impl.lobby.states.FrontlineAllVehiclesState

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

### frontline.gui.impl.lobby.states.FrontlineAllVehiclesState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineAllVehiclesState"
}

### frontline.gui.impl.lobby.states.FrontlineAllVehiclesState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineAllVehiclesState"
}

### frontline.gui.impl.lobby.states.FrontlineBattleAbilitiesLoadoutState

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
    "frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype"
  ]
}

### frontline.gui.impl.lobby.states.FrontlineConst

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE_ABILITIES", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.states.FrontlineConst._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineConst"
}

### frontline.gui.impl.lobby.states.FrontlineHangarAliases

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FRONTLINE_BATTLE_RESULTS", 
    "FRONTLINE_LOBBY_HANGAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.states.FrontlineHangarState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_FrontlineHangarState__appLoader", 
    "_FrontlineHangarState__getView", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### frontline.gui.impl.lobby.states.FrontlineHangarState._FrontlineHangarState__getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineHangarState"
}

### frontline.gui.impl.lobby.states.FrontlineHangarState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineHangarState"
}

### frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getConfirmationState", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype"
  ]
}

### frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState._getConfirmationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState"
}

### frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState"
}

### frontline.gui.impl.lobby.states.FrontlineLoadoutState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FrontlineLoadoutState__loadoutController", 
    "_Node__counter", 
    "_onExited", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutState"
  ]
}

### frontline.gui.impl.lobby.states.FrontlineLoadoutState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineLoadoutState"
}

### frontline.gui.impl.lobby.states.FrontlineLoadoutState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineLoadoutState"
}

### frontline.gui.impl.lobby.states.FrontlineLoadoutState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineLoadoutState"
}

### frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype"
  ]
}

### frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase"
}

### frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase"
}

### frontline.gui.impl.lobby.states.FrontlineModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_FrontlineModeState__epicController", 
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

### frontline.gui.impl.lobby.states.FrontlineModeState._hijackTransitionCondition

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineModeState"
}

### frontline.gui.impl.lobby.states.FrontlineModeState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineModeState"
}

### frontline.gui.impl.lobby.states.FrontlineModeState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineModeState"
}

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_FrontlinePostBattleResultsState__battleResults", 
    "_FrontlinePostBattleResultsState__getView", 
    "_FrontlinePostBattleResultsState__hangarSpace", 
    "_FrontlinePostBattleResultsState__preventNavigationOutside", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "getViewKey", 
    "goTo", 
    "prbDispatcher", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "gui.battle_results.service.PostBattleResultsStateMixin"
  ]
}

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._FrontlinePostBattleResultsState__getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._FrontlinePostBattleResultsState__preventNavigationOutside

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.goTo

- Kind: method
- Signature: (cls, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

### frontline.gui.impl.lobby.states.FrontlineRootHangarState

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

### frontline.gui.impl.lobby.states.FrontlineRootHangarState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineRootHangarState"
}

### frontline.gui.impl.lobby.states.FrontlineShellsLoadoutState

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

### frontline.gui.impl.lobby.states.FrontlineStateIDs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL_VEHICLES", 
    "BATTLE_ABILITIES", 
    "BATTLE_RESULTS", 
    "FINANCIAL_REPORT", 
    "FRONTLINE", 
    "HANGAR", 
    "LOADOUT_CONFIRM_LEAVE", 
    "OVERVIEW", 
    "PROGRESSION_SCREEN", 
    "ROOT", 
    "TEAM_SCORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.states.GuiImplViewLobbyState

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

### frontline.gui.impl.lobby.states.GuiImplViewLobbyState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.GuiImplViewLobbyState"
}

### frontline.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.GuiImplViewLobbyState"
}

### frontline.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadParams

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.GuiImplViewLobbyState"
}

### frontline.gui.impl.lobby.states.GuiImplViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.GuiImplViewLobbyState"
}

### frontline.gui.impl.lobby.states.HangarState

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

### frontline.gui.impl.lobby.states.HangarState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.HangarState"
}

### frontline.gui.impl.lobby.states.HangarState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.HangarState"
}

### frontline.gui.impl.lobby.states.HijackTransition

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

### frontline.gui.impl.lobby.states.HijackTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.HijackTransition"
}

### frontline.gui.impl.lobby.states.HijackTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.HijackTransition"
}

### frontline.gui.impl.lobby.states.IAppLoader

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

### frontline.gui.impl.lobby.states.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

### frontline.gui.impl.lobby.states.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.states.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.states.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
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

### frontline.gui.impl.lobby.states.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

### frontline.gui.impl.lobby.states.ILoadoutController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### frontline.gui.impl.lobby.states.ILoadoutController.clearInteractor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ILoadoutController"
}

### frontline.gui.impl.lobby.states.ILoadoutController.interactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.ILoadoutController"
}

### frontline.gui.impl.lobby.states.ILoadoutController.setInteractor

- Kind: method
- Signature: (self, interactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ILoadoutController"
}

### frontline.gui.impl.lobby.states.InfoPageScrollToSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE_SCENARIOS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.states.InfoPageScrollToSection._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.InfoPageScrollToSection"
}

### frontline.gui.impl.lobby.states.LobbyState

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

### frontline.gui.impl.lobby.states.LobbyState._LobbyState__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState._LobbyState__shouldDisposeView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState._LobbyState__subscribeToWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState.addGuardTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState.goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState.makeTransition

- Kind: method
- Signature: (self, transitionType, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState.parentOf

- Kind: method
- Signature: (cls, childStateCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

### frontline.gui.impl.lobby.states.LobbyStateDescription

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

### frontline.gui.impl.lobby.states.LobbyStateFlags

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

### frontline.gui.impl.lobby.states.PostBattleResultsStateMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.states.PostBattleTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PostBattleTab__hangarSpace", 
    "_onEntered", 
    "getNavigationDescription", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### frontline.gui.impl.lobby.states.PostBattleTab._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.PostBattleTab"
}

### frontline.gui.impl.lobby.states.PostBattleTab.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.PostBattleTab"
}

### frontline.gui.impl.lobby.states.PostBattleTab.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.PostBattleTab"
}

### frontline.gui.impl.lobby.states.ProgressionScreenState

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
    "_ProgressionScreenState__openInfoView", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### frontline.gui.impl.lobby.states.ProgressionScreenState._ProgressionScreenState__openInfoView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenState"
}

### frontline.gui.impl.lobby.states.ProgressionScreenState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenState"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ProgressionScreenView__checkHasNewRewards", 
    "_ProgressionScreenView__epicController", 
    "_ProgressionScreenView__frontlineLevel", 
    "_ProgressionScreenView__frontlineProgress", 
    "_ProgressionScreenView__isMaxLevel", 
    "_ProgressionScreenView__levelUpXp", 
    "_ProgressionScreenView__newRewardsCount", 
    "_ProgressionScreenView__onClaimRewards", 
    "_ProgressionScreenView__onClose", 
    "_ProgressionScreenView__onEpicUpdated", 
    "_ProgressionScreenView__onGameModeStatusChange", 
    "_ProgressionScreenView__rewardsSelectionWindow", 
    "_ProgressionScreenView__tooltipItems", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_fillTiersSection", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateFrontlineState", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__checkHasNewRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__frontlineLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__frontlineProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__isMaxLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__levelUpXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__newRewardsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__onClaimRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__onEpicUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__onGameModeStatusChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._fillTiersSection

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._updateFrontlineState

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.SFViewLobbyState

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

### frontline.gui.impl.lobby.states.SFViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.SFViewLobbyState"
}

### frontline.gui.impl.lobby.states.SFViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.SFViewLobbyState"
}

### frontline.gui.impl.lobby.states.StateFlags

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

### frontline.gui.impl.lobby.states.SubScopeSubLayerState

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

### frontline.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.SubScopeSubLayerState"
}

### frontline.gui.impl.lobby.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.SubScopeSubLayerState"
}

### frontline.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states.SubScopeSubLayerState"
}

### frontline.gui.impl.lobby.states.TransitionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### frontline.gui.impl.lobby.states.ViewKey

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

### frontline.gui.impl.lobby.states.WeakMethodProxy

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

### frontline.gui.impl.lobby.states._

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

### frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BattleAbilitiesLoadoutStatePrototype__openInfoView", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype._BattleAbilitiesLoadoutStatePrototype__openInfoView

- Kind: method
- Signature: (*_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype"
}

### frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype"
}

### frontline.gui.impl.lobby.states._FinancialReportTab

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
    "frontline.gui.impl.lobby.states.PostBattleTab"
  ]
}

### frontline.gui.impl.lobby.states._FlLoadoutConfirmStatePrototype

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

### frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype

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

### frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype"
}

### frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype._onEntered

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype"
}

### frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype"
}

### frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype"
}

### frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype.waitForResult

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype"
}

### frontline.gui.impl.lobby.states._OverviewTab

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
    "frontline.gui.impl.lobby.states.PostBattleTab"
  ]
}

### frontline.gui.impl.lobby.states._TeamScoreTab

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
    "frontline.gui.impl.lobby.states.PostBattleTab"
  ]
}

### frontline.gui.impl.lobby.states.becomeNonPlayerState

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.states.generateBasicLoadoutStateClasses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.states.getViewName

- Kind: function
- Signature: (viewAlias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.states.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### frontline.gui.impl.lobby.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.states.registerTransitions

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.impl.lobby.states.showFrontlineInfoWindow

- Kind: function
- Signature: (autoscrollSection=)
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

- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._EditVehiclePlaylistsState__handleRestrictedEvent (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._EditVehiclePlaylistsState__handleSwitchEnableFeature (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._EditVehiclePlaylistsState__preventTransition (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._getRestrictions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._onExited (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState.serializeParams (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineAllVehiclesState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlineAllVehiclesState._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineAllVehiclesState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlineAllVehiclesState.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineAllVehiclesState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineBattleAbilitiesLoadoutState — INHERITS → frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineBattleAbilitiesLoadoutState — INHERITS → gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineConst — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlineConst._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineConst — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineHangarAliases — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineHangarState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlineHangarState._FrontlineHangarState__getView (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineHangarState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlineHangarState.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineHangarState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState._getConfirmationState (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState — INHERITS → gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase — INHERITS → gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineLoadoutState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlineLoadoutState._onExited (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineLoadoutState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlineLoadoutState.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineLoadoutState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlineLoadoutState.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineLoadoutState — INHERITS → gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineModeState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlineModeState._hijackTransitionCondition (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineModeState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlineModeState.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineModeState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlineModeState.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineModeState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._FrontlinePostBattleResultsState__getView (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._FrontlinePostBattleResultsState__preventNavigationOutside (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._getViewLoadCtx (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._onExited (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.getViewKey (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.goTo (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.prbDispatcher (Runtime property descriptor)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState — INHERITS → gui.battle_results.service.PostBattleResultsStateMixin (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineRootHangarState — DECLARES_METHOD → frontline.gui.impl.lobby.states.FrontlineRootHangarState._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineRootHangarState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineShellsLoadoutState — INHERITS → gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineShellsLoadoutState — INHERITS → gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineStateIDs — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.GuiImplViewLobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- frontline.gui.impl.lobby.states.GuiImplViewLobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- frontline.gui.impl.lobby.states.GuiImplViewLobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- frontline.gui.impl.lobby.states.GuiImplViewLobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states.GuiImplViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.HangarState — DECLARES_METHOD → frontline.gui.impl.lobby.states.HangarState.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.HangarState — DECLARES_METHOD → frontline.gui.impl.lobby.states.HangarState.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.HangarState — INHERITS → gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype (Runtime class __bases__)
- frontline.gui.impl.lobby.states.HijackTransition — DECLARES_METHOD → frontline.gui.impl.lobby.states.HijackTransition.execute (Runtime class dictionary)
- frontline.gui.impl.lobby.states.HijackTransition — DECLARES_METHOD → frontline.gui.impl.lobby.states.HijackTransition.getPriority (Runtime class dictionary)
- frontline.gui.impl.lobby.states.HijackTransition — INHERITS → gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.attachCursor (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.changeSpace (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.createBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.createLobby (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.destroyBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.destroyLobby (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.detachCursor (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.getApp (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.getAppStateID (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.getDefBattleApp (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.getSpaceID (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.getWaitingWorker (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.handleKey (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.init (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.showLobby (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.switchAccountEntity (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.states.IAppLoader.syncCursor (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.getResultsVO (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.init (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.postResult (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.requestEmblem (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.requestResults (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.states.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.destroy (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.getAnchorParams (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.init (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.refreshSpace (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.removeVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.spaceLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.updateVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → frontline.gui.impl.lobby.states.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.IHangarSpace.inited (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.IHangarSpace.isModelLoaded (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.IHangarSpace.isPremium (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.IHangarSpace.space (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.IHangarSpace.spaceID (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.IHangarSpace.spaceInited (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.IHangarSpace.spacePath (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.IHangarSpace.videoCameraController (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.IHangarSpace.visibilityMask (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.ILoadoutController — DECLARES_METHOD → frontline.gui.impl.lobby.states.ILoadoutController.clearInteractor (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ILoadoutController — DECLARES_METHOD → frontline.gui.impl.lobby.states.ILoadoutController.setInteractor (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ILoadoutController — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.ILoadoutController.interactor (Runtime property descriptor)
- frontline.gui.impl.lobby.states.ILoadoutController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.states.InfoPageScrollToSection — DECLARES_METHOD → frontline.gui.impl.lobby.states.InfoPageScrollToSection._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.states.InfoPageScrollToSection — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.LobbyStateFlags — INHERITS → frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState.addGuardTransition (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState.compareParams (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState.getMachine (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState.getViewKey (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState.goBack (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState.goTo (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState.makeTransition (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState.parentOf (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.LobbyState.serializeParams (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- frontline.gui.impl.lobby.states.PostBattleResultsStateMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.PostBattleTab — DECLARES_METHOD → frontline.gui.impl.lobby.states.PostBattleTab._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states.PostBattleTab — DECLARES_METHOD → frontline.gui.impl.lobby.states.PostBattleTab.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states.PostBattleTab — DECLARES_METHOD → frontline.gui.impl.lobby.states.PostBattleTab.serializeParams (Runtime class dictionary)
- frontline.gui.impl.lobby.states.PostBattleTab — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.ProgressionScreenState — DECLARES_METHOD → frontline.gui.impl.lobby.states.ProgressionScreenState._ProgressionScreenState__openInfoView (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenState — DECLARES_METHOD → frontline.gui.impl.lobby.states.ProgressionScreenState.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__checkHasNewRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__onClaimRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__onClose (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__onEpicUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__onGameModeStatusChange (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.states.ProgressionScreenView._fillModel (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.states.ProgressionScreenView._fillTiersSection (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.states.ProgressionScreenView._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.states.ProgressionScreenView._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.states.ProgressionScreenView._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.states.ProgressionScreenView._updateFrontlineState (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.states.ProgressionScreenView.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.states.ProgressionScreenView.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_METHOD → frontline.gui.impl.lobby.states.ProgressionScreenView.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__frontlineLevel (Runtime property descriptor)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__frontlineProgress (Runtime property descriptor)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__isMaxLevel (Runtime property descriptor)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__levelUpXp (Runtime property descriptor)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__newRewardsCount (Runtime property descriptor)
- frontline.gui.impl.lobby.states.ProgressionScreenView — DECLARES_PROPERTY → frontline.gui.impl.lobby.states.ProgressionScreenView.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.states.ProgressionScreenView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.states.ProgressionScreenView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- frontline.gui.impl.lobby.states.SFViewLobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- frontline.gui.impl.lobby.states.SFViewLobbyState — DECLARES_METHOD → frontline.gui.impl.lobby.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states.SFViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.SubScopeSubLayerState — DECLARES_METHOD → frontline.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states.SubScopeSubLayerState — DECLARES_METHOD → frontline.gui.impl.lobby.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.SubScopeSubLayerState — DECLARES_METHOD → frontline.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.TransitionType — INHERITS → enum.IntEnum (Runtime class __bases__)
- frontline.gui.impl.lobby.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- frontline.gui.impl.lobby.states.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype — DECLARES_METHOD → frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype._BattleAbilitiesLoadoutStatePrototype__openInfoView (Runtime class dictionary)
- frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype — DECLARES_METHOD → frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states._FinancialReportTab — INHERITS → frontline.gui.impl.lobby.states.PostBattleTab (Runtime class __bases__)
- frontline.gui.impl.lobby.states._FlLoadoutConfirmStatePrototype — INHERITS → gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype (Runtime class __bases__)
- frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent (Runtime class dictionary)
- frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype._onExited (Runtime class dictionary)
- frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype — DECLARES_METHOD → frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype.waitForResult (Runtime class dictionary)
- frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states._OverviewTab — INHERITS → frontline.gui.impl.lobby.states.PostBattleTab (Runtime class __bases__)
- frontline.gui.impl.lobby.states._TeamScoreTab — INHERITS → frontline.gui.impl.lobby.states.PostBattleTab (Runtime class __bases__)
- frontline.gui.impl.lobby.states._ — INHERITS → gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- frontline.gui.impl.lobby.states._ — INHERITS → gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype (Runtime class __bases__)
- frontline.gui.impl.lobby.states.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- frontline.gui.impl.lobby.states — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- frontline.gui.impl.lobby.states — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- frontline.gui.impl.lobby.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- frontline.gui.impl.lobby.states — IMPORTS → gui.impl.lobby.hangar.playlists_states (Runtime module namespace reference)
- frontline.gui.impl.lobby.states — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:48Z | runtime_introspection | Read-only REPL inventory: 305 symbols and 311 relationships.
