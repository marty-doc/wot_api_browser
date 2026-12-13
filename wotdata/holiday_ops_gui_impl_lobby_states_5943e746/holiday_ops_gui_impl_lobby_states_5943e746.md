# holiday_ops.gui.impl.lobby.states runtime API

- Module: holiday_ops.gui.impl.lobby.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:09Z
- Symbols: 460
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 120, 
  "attribute_names": [
    "AssignmentsState", 
    "BaseState", 
    "CGF", 
    "CHALLENGE_TAB_TO_CAMERA_OBJ", 
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "ChallengeState", 
    "ChallengeTabState", 
    "ClientSelectableCameraObject", 
    "Collection1State", 
    "Collection2State", 
    "Collection3State", 
    "Collection4State", 
    "Collection5State", 
    "CollectionEntryState", 
    "CollectionState", 
    "EVENT_BUS_SCOPE", 
    "EntryState", 
    "FRIEND_GLADE_TAB_TO_OBJECTS", 
    "FRIEND_STATES_BY_OBJECT", 
    "FriendChallengeState", 
    "FriendGladeEntryState", 
    "FriendGladeFairState", 
    "FriendGladeFirState", 
    "FriendGladeInstallationState", 
    "FriendGladeResourcesState", 
    "FriendGladeState", 
    "FriendGladeTabState", 
    "FriendGladeTownState", 
    "FriendsState", 
    "GiftMachineState", 
    "GladeEntryState", 
    "GladeFairState", 
    "GladeFirState", 
    "GladeInstallationState", 
    "GladeResourcesState", 
    "GladeState", 
    "GladeTabState", 
    "GladeTownState", 
    "GuestsQuestsTokens", 
    "HOObjects", 
    "HOTabBarChallengeView", 
    "HOWidgetTopMenu", 
    "HangarCameraSystem", 
    "HeadquartersState", 
    "HolidayOps", 
    "HolidayOpsFriendHangarNavigationMixin", 
    "HolidayOpsNavigation", 
    "HolidayOpsNavigationMixin", 
    "HolidayOpsSoundEvents", 
    "HolidayOpsSoundsManager", 
    "HolidayOpsState", 
    "HolidayOpsStylePreviewMixin", 
    "IAppLoader", 
    "IBlurController", 
    "ICelebrityController", 
    "ICelebritySceneController", 
    "IFriendServiceController", 
    "IGiftMachineController", 
    "IHangarSpace", 
    "IHolidayOpsController", 
    "IHolidayOpsTutorialController", 
    "ISettingsCore", 
    "ImmediateSceneBlurConfig", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "MarketplaceState", 
    "MissionProgressTab", 
    "NewYearStorageKeys", 
    "NyTabBarFriendGladeView", 
    "NyTabBarMainView", 
    "NyTabBarMarketplaceView", 
    "PostBattleResultsEntryState", 
    "PreviousCollectionsState", 
    "R", 
    "RewardsState", 
    "STATES_BY_OBJECT", 
    "SackOwnerState", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "SubhangarStateGroupConfigProvider", 
    "SubstateRouter", 
    "TournamentCompletedState", 
    "TournamentState", 
    "TransitionType", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "ViewLobbyState", 
    "_SWITCH_OBJECT_SOUND_EVENTS", 
    "_goToLastViewedTab", 
    "_withoutInstantly", 
    "absolute_import", 
    "backport", 
    "checkSacksBuyingAbility", 
    "dependency", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "getHolidayOpsSetting", 
    "getLastPathSegment", 
    "getLobbyStateMachine", 
    "getMainMenuName", 
    "holidayOpsNavigationButton", 
    "isHangarState", 
    "partial", 
    "registerStates", 
    "registerTransitions", 
    "setHolidayOpsSetting", 
    "sf_lobby", 
    "showHOGiftMachineLootListView", 
    "showHOInfoViewWindow", 
    "showHangar", 
    "typing", 
    "visitor"
  ]
}

### holiday_ops.gui.impl.lobby.states.AssignmentsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getBackNavigationDescription"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin", 
    "holiday_ops.gui.impl.lobby.states.ChallengeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.states.AssignmentsState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.AssignmentsState"
}

### holiday_ops.gui.impl.lobby.states.BaseState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BaseState__hangarSpace", 
    "_BaseState__hoTutorialController", 
    "_BaseState__pendingGoTo", 
    "_BaseState__setPendingGoTo", 
    "_BaseState__settingsCore", 
    "_BaseState__startIntroInHangar", 
    "_app", 
    "_onEntered", 
    "addNavigationTransition", 
    "compareParams", 
    "getObject", 
    "goTo", 
    "playTransitionSound", 
    "serializeParams", 
    "switchCamera"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin", 
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### holiday_ops.gui.impl.lobby.states.BaseState._BaseState__setPendingGoTo

- Kind: method
- Signature: (cls, pendingGoTo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.BaseState"
}

### holiday_ops.gui.impl.lobby.states.BaseState._BaseState__startIntroInHangar

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.BaseState"
}

### holiday_ops.gui.impl.lobby.states.BaseState._app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.BaseState"
}

### holiday_ops.gui.impl.lobby.states.BaseState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.BaseState"
}

### holiday_ops.gui.impl.lobby.states.BaseState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.BaseState"
}

### holiday_ops.gui.impl.lobby.states.BaseState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.BaseState"
}

### holiday_ops.gui.impl.lobby.states.BaseState.getObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.BaseState"
}

### holiday_ops.gui.impl.lobby.states.BaseState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.BaseState"
}

### holiday_ops.gui.impl.lobby.states.BaseState.playTransitionSound

- Kind: method
- Signature: (self, objectName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.BaseState"
}

### holiday_ops.gui.impl.lobby.states.BaseState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.BaseState"
}

### holiday_ops.gui.impl.lobby.states.BaseState.switchCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.BaseState"
}

### holiday_ops.gui.impl.lobby.states.CameraMovementStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.states.CameraRelatedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### holiday_ops.gui.impl.lobby.states.ChallengeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getObject", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### holiday_ops.gui.impl.lobby.states.ChallengeState.getObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ChallengeState"
}

### holiday_ops.gui.impl.lobby.states.ChallengeState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ChallengeState"
}

### holiday_ops.gui.impl.lobby.states.ChallengeState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ChallengeState"
}

### holiday_ops.gui.impl.lobby.states.ChallengeTabState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getObject"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

### holiday_ops.gui.impl.lobby.states.ChallengeTabState.getObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ChallengeTabState"
}

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.deselectAll

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onDeselect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

### holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.switchCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject"
}

### holiday_ops.gui.impl.lobby.states.Collection1State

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
    "holiday_ops.gui.impl.lobby.states.CollectionState"
  ]
}

### holiday_ops.gui.impl.lobby.states.Collection2State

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
    "holiday_ops.gui.impl.lobby.states.CollectionState"
  ]
}

### holiday_ops.gui.impl.lobby.states.Collection3State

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
    "holiday_ops.gui.impl.lobby.states.CollectionState"
  ]
}

### holiday_ops.gui.impl.lobby.states.Collection4State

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
    "holiday_ops.gui.impl.lobby.states.CollectionState"
  ]
}

### holiday_ops.gui.impl.lobby.states.Collection5State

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
    "holiday_ops.gui.impl.lobby.states.CollectionState"
  ]
}

### holiday_ops.gui.impl.lobby.states.CollectionEntryState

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
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

### holiday_ops.gui.impl.lobby.states.CollectionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getObject"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

### holiday_ops.gui.impl.lobby.states.CollectionState.getObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.CollectionState"
}

### holiday_ops.gui.impl.lobby.states.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### holiday_ops.gui.impl.lobby.states.EntryState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_EntryState__celebrityController", 
    "_EntryState__celebritySceneController", 
    "_EntryState__hoController", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.ChallengeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.states.EntryState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.EntryState"
}

### holiday_ops.gui.impl.lobby.states.FriendChallengeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getObject"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin", 
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

### holiday_ops.gui.impl.lobby.states.FriendChallengeState.getObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendChallengeState"
}

### holiday_ops.gui.impl.lobby.states.FriendGladeEntryState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_FriendGladeEntryState__hoController", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.FriendGladeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.states.FriendGladeEntryState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendGladeEntryState"
}

### holiday_ops.gui.impl.lobby.states.FriendGladeFairState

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
    "holiday_ops.gui.impl.lobby.states.FriendGladeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.states.FriendGladeFirState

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
    "holiday_ops.gui.impl.lobby.states.FriendGladeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.states.FriendGladeInstallationState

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
    "holiday_ops.gui.impl.lobby.states.FriendGladeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.states.FriendGladeResourcesState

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
    "holiday_ops.gui.impl.lobby.states.FriendGladeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.states.FriendGladeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getObject", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### holiday_ops.gui.impl.lobby.states.FriendGladeState.getObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendGladeState"
}

### holiday_ops.gui.impl.lobby.states.FriendGladeState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendGladeState"
}

### holiday_ops.gui.impl.lobby.states.FriendGladeState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendGladeState"
}

### holiday_ops.gui.impl.lobby.states.FriendGladeTabState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getObject"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin", 
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

### holiday_ops.gui.impl.lobby.states.FriendGladeTabState.getObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendGladeTabState"
}

### holiday_ops.gui.impl.lobby.states.FriendGladeTownState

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
    "holiday_ops.gui.impl.lobby.states.FriendGladeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.states.FriendsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getBackNavigationDescription"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin", 
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

### holiday_ops.gui.impl.lobby.states.FriendsState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.FriendsState"
}

### holiday_ops.gui.impl.lobby.states.GiftMachineState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "STATE_ID", 
    "_GiftMachineState__giftMachineCtrl", 
    "_GiftMachineState__objectName", 
    "_GiftMachineState__update", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "getObject", 
    "registerTransitions"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

### holiday_ops.gui.impl.lobby.states.GiftMachineState._GiftMachineState__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GiftMachineState"
}

### holiday_ops.gui.impl.lobby.states.GiftMachineState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GiftMachineState"
}

### holiday_ops.gui.impl.lobby.states.GiftMachineState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GiftMachineState"
}

### holiday_ops.gui.impl.lobby.states.GiftMachineState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GiftMachineState"
}

### holiday_ops.gui.impl.lobby.states.GiftMachineState.getObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GiftMachineState"
}

### holiday_ops.gui.impl.lobby.states.GiftMachineState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GiftMachineState"
}

### holiday_ops.gui.impl.lobby.states.GladeEntryState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_GladeEntryState__hoController", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

### holiday_ops.gui.impl.lobby.states.GladeEntryState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeEntryState"
}

### holiday_ops.gui.impl.lobby.states.GladeFairState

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
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.states.GladeFirState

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
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.states.GladeInstallationState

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
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.states.GladeResourcesState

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
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.states.GladeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getObject", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### holiday_ops.gui.impl.lobby.states.GladeState.getObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeState"
}

### holiday_ops.gui.impl.lobby.states.GladeState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeState"
}

### holiday_ops.gui.impl.lobby.states.GladeState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeState"
}

### holiday_ops.gui.impl.lobby.states.GladeTabState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getObject"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

### holiday_ops.gui.impl.lobby.states.GladeTabState.getObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GladeTabState"
}

### holiday_ops.gui.impl.lobby.states.GladeTownState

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
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTION_TOKEN_PREFIX", 
    "ECONOMIC_GUESTS_TOKENS", 
    "GUESTS_ALL", 
    "GUEST_A", 
    "GUEST_ALL_COMPLETED", 
    "GUEST_A_COMPLETED", 
    "GUEST_DEPENDENCIES", 
    "GUEST_TOKEN", 
    "TOKEN_SACK_OWNER", 
    "generateDefaultActionToken", 
    "getGuestCompletedTokenName", 
    "getUIActionIconID", 
    "isActionToken"
  ], 
  "bases": [
    "holiday_ops_common.settings.GuestsQuestsConsts"
  ]
}

### holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens.generateDefaultActionToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens"
}

### holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens.getGuestCompletedTokenName

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens"
}

### holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens.getUIActionIconID

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens"
}

### holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens.isActionToken

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens"
}

### holiday_ops.gui.impl.lobby.states.HOObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.states.HOTabBarChallengeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "GUEST_A", 
    "HEADQUARTERS", 
    "SACK_OWNER", 
    "TOURNAMENT", 
    "TOURNAMENT_COMPLETED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.states.HOWidgetTopMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL_FRIEND_HANGAR", 
    "ALL_PLAYER_HANGAR", 
    "CHALLENGE", 
    "FRIENDS", 
    "FRIEND_CHALLENGE", 
    "FRIEND_GLADE", 
    "GIFT_MACHINE", 
    "GLADE", 
    "MARKETPLACE", 
    "REWARDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "ActiveCameraAccess", 
    "ActiveCameraIterate", 
    "CameraAccess", 
    "CameraActivated", 
    "CameraFlightAccess", 
    "CameraIterate", 
    "DofAccess", 
    "FlyByAccess", 
    "FovAccess", 
    "IdleAccess", 
    "OrbitAccess", 
    "OrbitActivated", 
    "OrbitIterate", 
    "ParallaxAccess", 
    "Reactions", 
    "ShiftAccess", 
    "TransformAccess", 
    "VehicleToCameraAlignmentAccess", 
    "_HangarCameraSystem__activateDOF", 
    "_HangarCameraSystem__calculateDynamicFov", 
    "_HangarCameraSystem__deactivateCameraComponents", 
    "_HangarCameraSystem__handleLobbyViewMouseEvent", 
    "_HangarCameraSystem__interpolateDOF", 
    "_HangarCameraSystem__interpolateFOV", 
    "_HangarCameraSystem__normaliseAngle", 
    "_HangarCameraSystem__onCameraSwitched", 
    "_HangarCameraSystem__onFlybyFinished", 
    "_HangarCameraSystem__onSetFovSetting", 
    "_HangarCameraSystem__setCameraShift", 
    "_HangarCameraSystem__setupCamera", 
    "_HangarCameraSystem__setupFlightParams", 
    "_HangarCameraSystem__startFlight", 
    "_HangarCameraSystem__switchByCameraName", 
    "_hangarSpace", 
    "_settingsCore", 
    "activateCamera", 
    "activateCameraFlyby", 
    "cameraExists", 
    "deactivateCameraFlyby", 
    "enableMovementByMouse", 
    "enablePlatoonMode", 
    "findCameraGameObjectByName", 
    "getCameraFlyBy", 
    "getCurrentCameraName", 
    "isCameraAdded", 
    "isCameraSwitching", 
    "moveCamera", 
    "onCameraAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onOrbitCameraActivated", 
    "resetCameraTarget", 
    "setDOFParams", 
    "setMinDist", 
    "switchByCameraName", 
    "switchToTank", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__activateDOF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Kind: method
- Signature: (self, shiftComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__setupCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Kind: method
- Signature: (self, gameObject, prevCameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__startFlight

- Kind: method
- Signature: (self, prevMatrix, targetMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.activateCamera

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.activateCameraFlyby

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.cameraExists

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.deactivateCameraFlyby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.enableMovementByMouse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.enablePlatoonMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.findCameraGameObjectByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.getCameraFlyBy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.getCurrentCameraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.isCameraAdded

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.isCameraSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.moveCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.onCameraAdded

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.onOrbitCameraActivated

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.resetCameraTarget

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.setDOFParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.setMinDist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.switchToTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HangarCameraSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.states.HeadquartersState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.ChallengeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.states.HeadquartersState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HeadquartersState"
}

### holiday_ops.gui.impl.lobby.states.HolidayOps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getNavigationDescription"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_navigationState", 
    "clear", 
    "closeMainViewInProcess", 
    "getCurrentMenuName", 
    "getCurrentObject", 
    "getNavigationState", 
    "onVSEObjectChanged", 
    "setCurrentMenuName", 
    "setObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.closeMainViewInProcess

- Kind: method
- Signature: (cls, isClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.getCurrentMenuName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.getCurrentObject

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.getNavigationState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.setCurrentMenuName

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.setObject

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getNavigationDescription"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 77, 
  "attribute_names": [
    "ADD_COLOR_FIR", 
    "ADD_TOY_BIG_GARLANDS", 
    "ADD_TOY_KITCHEN_ATTRACTION", 
    "ADD_TOY_KITCHEN_BBQ", 
    "ADD_TOY_KITCHEN_TABLE", 
    "ADD_TOY_SNOWTANK", 
    "ADD_TOY_SNOWTANK_LIGHT", 
    "ADD_TOY_TREE", 
    "ADD_TOY_TREE_DOWN", 
    "ALBUM_SELECT_2018", 
    "ALBUM_SELECT_2018_EXIT", 
    "ALBUM_SELECT_2019", 
    "ALBUM_SELECT_2019_EXIT", 
    "ALBUM_SELECT_2020", 
    "ALBUM_SELECT_2020_EXIT", 
    "ALBUM_SELECT_2021", 
    "ALBUM_SELECT_2021_EXIT", 
    "ALBUM_SELECT_2022", 
    "ALBUM_SELECT_2022_EXIT", 
    "ALBUM_SELECT_2023", 
    "ALBUM_SELECT_2023_EXIT", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_A_EXIT", 
    "CELEBRITY_CAT", 
    "CELEBRITY_CAT_EXIT", 
    "CELEBRITY_EXIT", 
    "CELEBRITY_HQ", 
    "CELEBRITY_HQ_EXIT", 
    "CELEBRITY_SCREEN_REWARD", 
    "CELEBRITY_SCREEN_REWARD_EXIT", 
    "CHALLENGE", 
    "CHALLENGE_EXIT", 
    "CHANGE_CITY_NAME", 
    "CITY_NAME_SELECTING_ENTER", 
    "ENTER_CUSTOM", 
    "FAIR", 
    "FAIR_EXIT", 
    "FRIENDS", 
    "FRIENDS_EXIT", 
    "FRIEND_HANGAR_ENTER", 
    "FRIEND_HANGAR_EXIT", 
    "GIFT_MACHINE_DEFAULT_TRANSITION", 
    "GIFT_MACHINE_SWITCH", 
    "GLADE", 
    "GLADE_EXIT", 
    "MARKETPLACE", 
    "MARKETPLACE_EXIT", 
    "REMOVE_COLOR_FIR", 
    "REMOVE_SACK_OWNER_EFFECT", 
    "REMOVE_TOY_EFFECT_CIRCLE", 
    "REMOVE_TOY_EFFECT_EXPL", 
    "REMOVE_TOY_EFFECT_SMALL", 
    "RESOURCES", 
    "RESOURCES_EXIT", 
    "REWARDS_LEVELS", 
    "REWARDS_LEVELS_EXIT", 
    "SACK_OWNER", 
    "SACK_OWNER_EXIT", 
    "SIDE_BAR_CLICK", 
    "SNOWTANK", 
    "SNOWTANK_EXIT", 
    "TAB_BAR_CLICK", 
    "TOYS", 
    "TOYS_EXIT", 
    "TRANSITION_CELEBRITY", 
    "TRANSITION_FAIR", 
    "TRANSITION_INSTALLATION", 
    "TRANSITION_RESOURCES", 
    "TRANSITION_TREE", 
    "TREE", 
    "TREE_EXIT", 
    "TUTORIAL_START", 
    "UNDER_SPACE", 
    "UNDER_SPACE_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_HolidayOpsSoundsManager__getCustomStateGroup", 
    "_HolidayOpsSoundsManager__getValueByKey", 
    "_HolidayOpsSoundsManager__playEvent", 
    "_hoController", 
    "clear", 
    "onEnterView", 
    "onExitView", 
    "playEvent", 
    "setEnterViewState", 
    "setFriendHangarState", 
    "setGiftMachineAnimState", 
    "setGiftMachineState", 
    "setHangarFilteredState", 
    "setHangarPlaceFriends", 
    "setOverlayState", 
    "setRTPC", 
    "setState", 
    "setSwitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey

- Kind: method
- Signature: (self, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent

- Kind: method
- Signature: (self, eventKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.onEnterView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.onExitView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.playEvent

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setEnterViewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setFriendHangarState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setGiftMachineAnimState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setGiftMachineState

- Kind: method
- Signature: (cls, isShop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setHangarFilteredState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setHangarPlaceFriends

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setOverlayState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setRTPC

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setState

- Kind: method
- Signature: (cls, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setSwitch

- Kind: method
- Signature: (cls, group, switch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_HolidayOpsState__DEFAULT_CAMERAS", 
    "_HolidayOpsState__friendsService", 
    "_HolidayOpsState__handleSelectedEntityUpdated", 
    "_HolidayOpsState__hangarSpace", 
    "_HolidayOpsState__hoController", 
    "_HolidayOpsState__restoreObjectCamera", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getView", 
    "_onEntered", 
    "_onExited", 
    "_switchCameraToTank", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin", 
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsState._HolidayOpsState__restoreObjectCamera

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsState._getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsState._switchCameraToTank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsState"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_onEntered", 
    "registerTransitions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin"
}

### holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader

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

### holiday_ops.gui.impl.lobby.states.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IAppLoader"
}

### holiday_ops.gui.impl.lobby.states.IBlurController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "createBlur", 
    "getSettingsByAlias"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.states.IBlurController.createBlur

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IBlurController"
}

### holiday_ops.gui.impl.lobby.states.IBlurController.getSettingsByAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IBlurController"
}

### holiday_ops.gui.impl.lobby.states.ICelebrityController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "doActionByCelebActionToken", 
    "getAllReceivedTokens", 
    "getAllTokens", 
    "getCompletedGuestQuestsCount", 
    "isGuestQuestCompleted", 
    "isGuestQuestsCompletedFully", 
    "onCelebActionTokenUpdated", 
    "onCelebCompletedTokensUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.states.ICelebrityController.doActionByCelebActionToken

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.states.ICelebrityController.getAllReceivedTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.states.ICelebrityController.getAllTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.states.ICelebrityController.getCompletedGuestQuestsCount

- Kind: method
- Signature: (self, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.states.ICelebrityController.isGuestQuestCompleted

- Kind: method
- Signature: (self, guestQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.states.ICelebrityController.isGuestQuestsCompletedFully

- Kind: method
- Signature: (self, guestNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "completedDayQuestsMask", 
    "completedQuestsCount", 
    "fullyCompletedDayQuestsMask", 
    "fullyCompletedQuestsCount", 
    "hasNewCompletedQuests", 
    "isChallengeCompleted", 
    "isInChallengeView", 
    "marathonQuests", 
    "onEnterChallenge", 
    "onExitChallenge", 
    "onQuestsUpdated", 
    "quests", 
    "questsCount", 
    "tokens"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.completedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.completedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.fullyCompletedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.fullyCompletedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.hasNewCompletedQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.isChallengeCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.isInChallengeView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.marathonQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.onEnterChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.onExitChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.quests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.questsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.states.ICelebritySceneController.tokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.states.IGiftMachineController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "canApplyCoin", 
    "canRedButtonPress", 
    "canSkipAnim", 
    "getLootListInfo", 
    "goToBuyState", 
    "isBuyCoinVisited", 
    "isBuyingCoinsAvailable", 
    "isEnable", 
    "isGiftMachineBusy", 
    "machineState", 
    "onBuyStateChanged", 
    "onGoToBuyTokens", 
    "onLootListInfoUpdated", 
    "onLootListInfoWindowStateChanged", 
    "onRedButtonPress", 
    "onRedButtonStateChanged", 
    "onSkipAnimStateChanged", 
    "setInRequestState", 
    "setMachineState", 
    "updateGiftMachineBusyStatus"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.canApplyCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.canRedButtonPress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.canSkipAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.getLootListInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.goToBuyState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.isBuyCoinVisited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.isBuyingCoinsAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.isEnable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.isGiftMachineBusy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.machineState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.setInRequestState

- Kind: method
- Signature: (self, isInRequest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.setMachineState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

### holiday_ops.gui.impl.lobby.states.IGiftMachineController.updateGiftMachineBusyStatus

- Kind: method
- Signature: (self, isBusy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IGiftMachineController"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace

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

### holiday_ops.gui.impl.lobby.states.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "canStartTutorial", 
    "inProgress", 
    "markNameSelected", 
    "moveCameraToOverview", 
    "moveCameraToTop", 
    "onFlybyFinished", 
    "onIntroEnd", 
    "resetCameraToObject", 
    "startIntro"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.canStartTutorial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.inProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.markNameSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.moveCameraToOverview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.moveCameraToTop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.resetCameraToObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController"
}

### holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.startIntro

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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

### holiday_ops.gui.impl.lobby.states.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.states.ImmediateSceneBlurConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.states.LobbyState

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

### holiday_ops.gui.impl.lobby.states.LobbyState._LobbyState__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState._LobbyState__shouldDisposeView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState._LobbyState__subscribeToWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState.addGuardTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState.goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState.makeTransition

- Kind: method
- Signature: (self, transitionType, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState.parentOf

- Kind: method
- Signature: (cls, childStateCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.LobbyState"
}

### holiday_ops.gui.impl.lobby.states.LobbyStateDescription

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

### holiday_ops.gui.impl.lobby.states.LobbyStateFlags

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

### holiday_ops.gui.impl.lobby.states.MarketplaceState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "_MarketplaceState__hoController", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "getObject", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### holiday_ops.gui.impl.lobby.states.MarketplaceState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.MarketplaceState"
}

### holiday_ops.gui.impl.lobby.states.MarketplaceState.getObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.MarketplaceState"
}

### holiday_ops.gui.impl.lobby.states.MarketplaceState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.MarketplaceState"
}

### holiday_ops.gui.impl.lobby.states.MarketplaceState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.MarketplaceState"
}

### holiday_ops.gui.impl.lobby.states.MissionProgressTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "entryState", 
    "loadingState", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.MissionProgressTabProto"
  ]
}

### holiday_ops.gui.impl.lobby.states.MissionProgressTab.entryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.MissionProgressTab"
}

### holiday_ops.gui.impl.lobby.states.MissionProgressTab.loadingState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.states.MissionProgressTab"
}

### holiday_ops.gui.impl.lobby.states.MissionProgressTab.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.MissionProgressTab"
}

### holiday_ops.gui.impl.lobby.states.NewYearStorageKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BOOL_FLAGS", 
    "NY_INTRO_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.states.NyTabBarFriendGladeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "FAIR", 
    "FIR", 
    "INSTALLATION", 
    "RESOURCES", 
    "TOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.states.NyTabBarMainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "FAIR", 
    "FIR", 
    "INSTALLATION", 
    "RESOURCES", 
    "TOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.states.NyTabBarMarketplaceView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ALL", 
    "MAXIMUM_UNIQUE_TABS", 
    "NY18_CATEGORY", 
    "NY19_CATEGORY", 
    "NY20_CATEGORY", 
    "NY21_CATEGORY", 
    "NY22_CATEGORY", 
    "NY23_CATEGORY", 
    "NY24_CATEGORY", 
    "NY25_CATEGORY", 
    "NY26_CATEGORY", 
    "PREVIOUS_CATEGORIES", 
    "PREVIOUS_CATEGORY", 
    "REVERSED_ALL", 
    "VISIBLE_CATEGORIES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState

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
    "gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
  ]
}

### holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState"
}

### holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState"
}

### holiday_ops.gui.impl.lobby.states.PreviousCollectionsState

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
    "holiday_ops.gui.impl.lobby.states.CollectionState"
  ]
}

### holiday_ops.gui.impl.lobby.states.RewardsState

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
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

### holiday_ops.gui.impl.lobby.states.SackOwnerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getBackNavigationDescription"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin", 
    "holiday_ops.gui.impl.lobby.states.ChallengeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.states.SackOwnerState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SackOwnerState"
}

### holiday_ops.gui.impl.lobby.states.StateFlags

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

### holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState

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

### holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState"
}

### holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState"
}

### holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState"
}

### holiday_ops.gui.impl.lobby.states.SubhangarStateGroupConfigProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.states.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SubhangarStateGroupConfigProvider"
}

### holiday_ops.gui.impl.lobby.states.SubstateRouter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### holiday_ops.gui.impl.lobby.states.SubstateRouter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SubstateRouter"
}

### holiday_ops.gui.impl.lobby.states.SubstateRouter.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SubstateRouter"
}

### holiday_ops.gui.impl.lobby.states.SubstateRouter.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SubstateRouter"
}

### holiday_ops.gui.impl.lobby.states.SubstateRouter.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.SubstateRouter"
}

### holiday_ops.gui.impl.lobby.states.TournamentCompletedState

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
    "holiday_ops.gui.impl.lobby.states.TournamentState"
  ]
}

### holiday_ops.gui.impl.lobby.states.TournamentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_TOURNAMENT_BLUR_SETTINGS_KEY", 
    "_TournamentState__blurCtrl", 
    "_TournamentState__hangarSpace", 
    "_onEntered", 
    "_onExited", 
    "getBackNavigationDescription", 
    "registerTransitions", 
    "switchBlur"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.ChallengeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.states.TournamentState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.TournamentState"
}

### holiday_ops.gui.impl.lobby.states.TournamentState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.TournamentState"
}

### holiday_ops.gui.impl.lobby.states.TournamentState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.TournamentState"
}

### holiday_ops.gui.impl.lobby.states.TournamentState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.TournamentState"
}

### holiday_ops.gui.impl.lobby.states.TournamentState.switchBlur

- Kind: method
- Signature: (self, hasBlur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.TournamentState"
}

### holiday_ops.gui.impl.lobby.states.TransitionType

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

### holiday_ops.gui.impl.lobby.states.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HOLIDAY_OPS", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### holiday_ops.gui.impl.lobby.states.ViewKey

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

### holiday_ops.gui.impl.lobby.states.ViewLobbyState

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

### holiday_ops.gui.impl.lobby.states.ViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ViewLobbyState"
}

### holiday_ops.gui.impl.lobby.states.ViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.states.ViewLobbyState"
}

### holiday_ops.gui.impl.lobby.states._goToLastViewedTab

- Kind: function
- Signature: (entryState, tabName, defaultStateCls, instantly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.states._withoutInstantly

- Kind: function
- Signature: (params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.states.checkSacksBuyingAbility

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.states.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### holiday_ops.gui.impl.lobby.states.getHolidayOpsSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.states.getLastPathSegment

- Kind: function
- Signature: (stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.states.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.states.getMainMenuName

- Kind: function
- Signature: (stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.states.holidayOpsNavigationButton

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "tooltipBody", 
      "type": "__builtin__.unicode"
    }, 
    {
      "name": "tooltipHeader", 
      "type": "__builtin__.unicode"
    }, 
    {
      "name": "type", 
      "type": "gui.lobby_state_machine.states.Type"
    }, 
    {
      "name": "onMoreInfoRequested", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "label", 
      "type": "__builtin__.unicode"
    }
  ], 
  "class": "gui.lobby_state_machine.states.Info"
}

### holiday_ops.gui.impl.lobby.states.isHangarState

- Kind: function
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.states.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.states.registerTransitions

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.states.setHolidayOpsSetting

- Kind: function
- Signature: (settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.states.sf_lobby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

### holiday_ops.gui.impl.lobby.states.showHOGiftMachineLootListView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.states.showHOInfoViewWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.states.showHangar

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

- holiday_ops.gui.impl.lobby.states.AssignmentsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.AssignmentsState.getBackNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.AssignmentsState — INHERITS → holiday_ops.gui.impl.lobby.states.ChallengeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.AssignmentsState — INHERITS → holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.BaseState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.BaseState._BaseState__setPendingGoTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.BaseState._BaseState__startIntroInHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.BaseState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.BaseState.addNavigationTransition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.BaseState.compareParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.BaseState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.BaseState.goTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.BaseState.playTransitionSound (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.BaseState.serializeParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.BaseState.switchCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.BaseState — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.BaseState._app (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.BaseState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.BaseState — INHERITS → holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.CameraMovementStates — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ChallengeState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ChallengeState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ChallengeState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ChallengeState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ChallengeState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ChallengeState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ChallengeState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ChallengeTabState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ChallengeTabState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ChallengeTabState — INHERITS → holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.setState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject.state (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ClientSelectableCameraObject — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.Collection1State — INHERITS → holiday_ops.gui.impl.lobby.states.CollectionState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.Collection2State — INHERITS → holiday_ops.gui.impl.lobby.states.CollectionState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.Collection3State — INHERITS → holiday_ops.gui.impl.lobby.states.CollectionState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.Collection4State — INHERITS → holiday_ops.gui.impl.lobby.states.CollectionState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.Collection5State — INHERITS → holiday_ops.gui.impl.lobby.states.CollectionState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.CollectionEntryState — INHERITS → holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.CollectionState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.CollectionState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.CollectionState — INHERITS → holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.EntryState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.EntryState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.EntryState — INHERITS → holiday_ops.gui.impl.lobby.states.ChallengeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendChallengeState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.FriendChallengeState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendChallengeState — INHERITS → holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendChallengeState — INHERITS → holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeEntryState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.FriendGladeEntryState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendGladeEntryState — INHERITS → holiday_ops.gui.impl.lobby.states.FriendGladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeFairState — INHERITS → holiday_ops.gui.impl.lobby.states.FriendGladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeFirState — INHERITS → holiday_ops.gui.impl.lobby.states.FriendGladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeInstallationState — INHERITS → holiday_ops.gui.impl.lobby.states.FriendGladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeResourcesState — INHERITS → holiday_ops.gui.impl.lobby.states.FriendGladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.FriendGladeState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendGladeState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.FriendGladeState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendGladeState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.FriendGladeState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendGladeState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeTabState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.FriendGladeTabState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendGladeTabState — INHERITS → holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeTabState — INHERITS → holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendGladeTownState — INHERITS → holiday_ops.gui.impl.lobby.states.FriendGladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.FriendsState.getBackNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.FriendsState — INHERITS → holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.FriendsState — INHERITS → holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GiftMachineState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.GiftMachineState._GiftMachineState__update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GiftMachineState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.GiftMachineState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GiftMachineState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.GiftMachineState._onExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GiftMachineState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.GiftMachineState.getNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GiftMachineState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.GiftMachineState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GiftMachineState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.GiftMachineState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GiftMachineState — INHERITS → holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeEntryState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.GladeEntryState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GladeEntryState — INHERITS → holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeFairState — INHERITS → holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeFirState — INHERITS → holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeInstallationState — INHERITS → holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeResourcesState — INHERITS → holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.GladeState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GladeState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.GladeState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GladeState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.GladeState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GladeState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeTabState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.GladeTabState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GladeTabState — INHERITS → holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GladeTownState — INHERITS → holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.GuestsQuestsTokens — INHERITS → holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HOObjects — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HOTabBarChallengeView — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HOWidgetTopMenu — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.activateCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.cameraExists (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.moveCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.setMinDist (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.switchToTank (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.tick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HangarCameraSystem.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HangarCameraSystem — INHERITS → CGF.System (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HeadquartersState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HeadquartersState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HeadquartersState — INHERITS → holiday_ops.gui.impl.lobby.states.ChallengeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin.getNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsFriendHangarNavigationMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin.getNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsNavigation — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundEvents — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.onEnterView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.onExitView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setEnterViewState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setFriendHangarState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setGiftMachineAnimState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setGiftMachineState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setHangarFilteredState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setHangarPlaceFriends (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setOverlayState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setRTPC (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager.setSwitch (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsSoundsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsState._HolidayOpsState__restoreObjectCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsState._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsState._onExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsState._switchCameraToTank (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOpsState — INHERITS → holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.HolidayOps — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.attachCursor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.changeSpace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.createBattle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.createLobby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.destroyBattle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.destroyLobby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.detachCursor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.getApp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.getAppStateID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.getDefBattleApp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.getSpaceID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.getWaitingWorker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.handleKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.showLobby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.switchAccountEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IAppLoader.syncCursor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.IBlurController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IBlurController.createBlur (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IBlurController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IBlurController.getSettingsByAlias (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IBlurController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ICelebrityController.doActionByCelebActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ICelebrityController.getAllReceivedTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ICelebrityController.getAllTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ICelebrityController.getCompletedGuestQuestsCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ICelebrityController.isGuestQuestCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ICelebrityController.isGuestQuestsCompletedFully (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ICelebrityController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ICelebritySceneController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IGiftMachineController.getLootListInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IGiftMachineController.goToBuyState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IGiftMachineController.setInRequestState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IGiftMachineController.setMachineState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IGiftMachineController.updateGiftMachineBusyStatus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IGiftMachineController.canApplyCoin (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IGiftMachineController.canRedButtonPress (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IGiftMachineController.canSkipAnim (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IGiftMachineController.isBuyCoinVisited (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IGiftMachineController.isBuyingCoinsAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IGiftMachineController.isEnable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IGiftMachineController.isGiftMachineBusy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IGiftMachineController.machineState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IGiftMachineController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.destroy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.getAnchorParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.refreshSpace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.removeVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.spaceLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.updateVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHangarSpace.inited (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHangarSpace.isModelLoaded (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHangarSpace.isPremium (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHangarSpace.space (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHangarSpace.spaceID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHangarSpace.spaceInited (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHangarSpace.spacePath (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHangarSpace.videoCameraController (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHangarSpace.visibilityMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.canStartTutorial (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.inProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.markNameSelected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.moveCameraToOverview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.moveCameraToTop (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.resetCameraToObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController.startIntro (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.IHolidayOpsTutorialController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ISettingsCore.applySetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ISettingsCore.applySettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ISettingsCore.applyStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ISettingsCore.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ISettingsCore.clearStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ISettingsCore.confirmChanges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ISettingsCore.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ISettingsCore.getApplyMethod (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ISettingsCore.getSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ISettingsCore.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ISettingsCore.isSettingChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ISettingsCore.packSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ISettingsCore.previewSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ISettingsCore.revertSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ISettingsCore.interfaceScale (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ISettingsCore.isReady (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ISettingsCore.options (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ISettingsCore.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.ISettingsCore.storages (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ImmediateSceneBlurConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.LobbyStateFlags — INHERITS → frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState.addGuardTransition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState.compareParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState.getMachine (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState.getViewKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState.goBack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState.goTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState.makeTransition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState.parentOf (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.LobbyState.serializeParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.LobbyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.MarketplaceState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.MarketplaceState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.MarketplaceState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.MarketplaceState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.MarketplaceState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.MarketplaceState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.MarketplaceState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.MarketplaceState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.MarketplaceState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.MissionProgressTab — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.MissionProgressTab.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.MissionProgressTab — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.MissionProgressTab.entryState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.MissionProgressTab — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.states.MissionProgressTab.loadingState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.states.MissionProgressTab — INHERITS → gui.impl.lobby.battle_results.states.MissionProgressTabProto (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.NewYearStorageKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.NyTabBarFriendGladeView — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.NyTabBarMainView — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.NyTabBarMarketplaceView — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.PostBattleResultsEntryState — INHERITS → gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.PreviousCollectionsState — INHERITS → holiday_ops.gui.impl.lobby.states.CollectionState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.RewardsState — INHERITS → holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.SackOwnerState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.SackOwnerState.getBackNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SackOwnerState — INHERITS → holiday_ops.gui.impl.lobby.states.ChallengeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.SackOwnerState — INHERITS → holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.SubhangarStateGroupConfigProvider — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SubhangarStateGroupConfigProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.SubstateRouter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.SubstateRouter.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SubstateRouter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.SubstateRouter.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SubstateRouter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.SubstateRouter.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SubstateRouter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.SubstateRouter.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.SubstateRouter — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.TournamentCompletedState — INHERITS → holiday_ops.gui.impl.lobby.states.TournamentState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.TournamentState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.TournamentState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.TournamentState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.TournamentState._onExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.TournamentState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.TournamentState.getBackNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.TournamentState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.TournamentState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.TournamentState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.TournamentState.switchBlur (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.TournamentState — INHERITS → holiday_ops.gui.impl.lobby.states.ChallengeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.TransitionType — INHERITS → enum.IntEnum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.ViewLobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ViewLobbyState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.states.ViewLobbyState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.states.ViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states.sf_lobby — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.states — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.states — EXPOSES_RUNTIME_INSTANCE → gui.lobby_state_machine.states.Info (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.states — IMPORTS → CGF (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.states — IMPORTS → frameworks_common.state_machine.visitor (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.states — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:09Z | runtime_introspection | Read-only REPL inventory: 460 symbols and 458 relationships.
