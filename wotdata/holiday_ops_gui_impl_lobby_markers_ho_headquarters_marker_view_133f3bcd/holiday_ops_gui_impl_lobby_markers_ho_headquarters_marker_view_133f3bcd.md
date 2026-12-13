# holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view runtime API

- Module: holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:06Z
- Symbols: 192
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "GuestsQuestsTokens", 
    "HOHangarMarkerView", 
    "HOHeadquartersMarkerView", 
    "HoHeadquartersMarkerModel", 
    "HolidayOpsNavigation", 
    "ICelebrityController", 
    "ICelebritySceneController", 
    "IFriendServiceController", 
    "IHangarSpace", 
    "IHolidayOpsController", 
    "LevelState", 
    "R", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "getTotalSacksCount"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens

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

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens.generateDefaultActionToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens.getGuestCompletedTokenName

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens.getUIActionIconID

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens.isActionToken

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_HOHangarMarkerView__ACTIVE_WINDOW_STATUSES", 
    "_HOHangarMarkerView__ALIASES_WITHOUT_MARKERS", 
    "_HOHangarMarkerView__LAYERS_WITHOUT_MARKERS", 
    "_HOHangarMarkerView__STATES_WITHOUT_MARKERS", 
    "_HOHangarMarkerView__guiLoader", 
    "_HOHangarMarkerView__onWindowStatusChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canShowMarkers", 
    "_finalize", 
    "_hoController", 
    "_onLoading", 
    "_setMarkerVisible", 
    "_settingsCore", 
    "_updateMarkerVisibility"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView._HOHangarMarkerView__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueID, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView._canShowMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView._setMarkerVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView._updateMarkerVisibility

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_HOHeadquartersMarkerView__celebrityController", 
    "_HOHeadquartersMarkerView__celebritySceneController", 
    "_HOHeadquartersMarkerView__getLevelState", 
    "_HOHeadquartersMarkerView__hangarSpace", 
    "_HOHeadquartersMarkerView__onAnimationEnd", 
    "_HOHeadquartersMarkerView__onDataUpdated", 
    "_HOHeadquartersMarkerView__onHangarSpaceCreated", 
    "_HOHeadquartersMarkerView__onObjectStateChanged", 
    "_HOHeadquartersMarkerView__updateMarker", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_friendService", 
    "_getEvents", 
    "_hoController", 
    "_onHidden", 
    "_onLoading", 
    "_onShown", 
    "_setMarkerVisible", 
    "isLobbyMode", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.markers.ho_hangar_marker_view.HOHangarMarkerView"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._HOHeadquartersMarkerView__getLevelState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._HOHeadquartersMarkerView__onAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._HOHeadquartersMarkerView__onDataUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._HOHeadquartersMarkerView__onHangarSpaceCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._HOHeadquartersMarkerView__onObjectStateChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._HOHeadquartersMarkerView__updateMarker

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._setMarkerVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView.isLobbyMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getIsFriendHangar", 
    "getIsHangarReady", 
    "getIsLobby", 
    "getIsVisible", 
    "getLevelState", 
    "getSacksCount", 
    "getSyncInitiator", 
    "onAnimationEnd", 
    "setIsFriendHangar", 
    "setIsHangarReady", 
    "setIsLobby", 
    "setIsVisible", 
    "setLevelState", 
    "setSacksCount", 
    "setSyncInitiator"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.getIsFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.getIsHangarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.getIsLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.getIsVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.getLevelState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.getSacksCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.setIsFriendHangar

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.setIsHangarReady

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.setIsLobby

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.setIsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.setLevelState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.setSacksCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation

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

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation.closeMainViewInProcess

- Kind: method
- Signature: (cls, isClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation.getCurrentMenuName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation.getCurrentObject

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation.getNavigationState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation.setCurrentMenuName

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation.setObject

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController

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

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController.doActionByCelebActionToken

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController.getAllReceivedTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController.getAllTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController.getCompletedGuestQuestsCount

- Kind: method
- Signature: (self, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController.isGuestQuestCompleted

- Kind: method
- Signature: (self, guestQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController.isGuestQuestsCompletedFully

- Kind: method
- Signature: (self, guestNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController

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

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.completedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.completedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.fullyCompletedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.fullyCompletedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.hasNewCompletedQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.isChallengeCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.isInChallengeView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.marathonQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.onEnterChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.onExitChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.quests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.questsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.tokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController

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

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace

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

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController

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

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.LevelState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT", 
    "NUMBER", 
    "ZERO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings"
}

### holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.getTotalSacksCount

- Kind: function
- Signature: (*args, **kwargs)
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

- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.GuestsQuestsTokens — INHERITS → holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView._HOHangarMarkerView__onWindowStatusChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView._canShowMarkers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView._setMarkerVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView._updateMarkerVisibility (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHangarMarkerView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._HOHeadquartersMarkerView__getLevelState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._HOHeadquartersMarkerView__onAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._HOHeadquartersMarkerView__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._HOHeadquartersMarkerView__onHangarSpaceCreated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._HOHeadquartersMarkerView__onObjectStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._HOHeadquartersMarkerView__updateMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._onHidden (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._onShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView._setMarkerVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView.isLobbyMode (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HOHeadquartersMarkerView — INHERITS → holiday_ops.gui.impl.lobby.markers.ho_hangar_marker_view.HOHangarMarkerView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.getIsFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.getIsHangarReady (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.getIsLobby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.getIsVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.getLevelState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.getSacksCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.getSyncInitiator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.setIsFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.setIsHangarReady (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.setIsLobby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.setIsVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.setLevelState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.setSacksCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel.setSyncInitiator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HoHeadquartersMarkerModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.HolidayOpsNavigation — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController.doActionByCelebActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController.getAllReceivedTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController.getAllTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController.getCompletedGuestQuestsCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController.isGuestQuestCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController.isGuestQuestsCompletedFully (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebrityController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ICelebritySceneController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.destroy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.getAnchorParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.refreshSpace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.removeVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.spaceLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.updateVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.inited (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.isModelLoaded (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.isPremium (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.space (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.spaceID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.spaceInited (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.spacePath (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.videoCameraController (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace.visibilityMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.LevelState — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.markers.ho_headquarters_marker_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:06Z | runtime_introspection | Read-only REPL inventory: 192 symbols and 191 relationships.
