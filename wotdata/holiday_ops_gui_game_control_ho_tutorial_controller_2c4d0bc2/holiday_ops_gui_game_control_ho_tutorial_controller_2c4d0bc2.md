# holiday_ops.gui.game_control.ho_tutorial_controller runtime API

- Module: holiday_ops.gui.game_control.ho_tutorial_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:34Z
- Symbols: 262
- Resources: 0

## Runtime symbols

### holiday_ops.gui.game_control.ho_tutorial_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "Event", 
    "EventManager", 
    "HOObjects", 
    "HO_TUTORIAL_NOTIFICATION_LOCK_KEY", 
    "HolidayOpsNavigation", 
    "HolidayOpsSoundEvents", 
    "HolidayOpsSoundsManager", 
    "HolidayOpsTutorialController", 
    "IGuiLoader", 
    "IHangarSpace", 
    "IHolidayOpsController", 
    "IHolidayOpsTutorialController", 
    "IItemsCache", 
    "IOverlayController", 
    "ISettingsCore", 
    "IStoryModeController", 
    "NewYearStorageKeys", 
    "TypeView", 
    "_INTRO_CAMERAS", 
    "_INTRO_CAMERA_END", 
    "_INTRO_CAMERA_START", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getHOGeneralConfig", 
    "hangar_camera_manager", 
    "lockNotificationManager", 
    "lockNotifications", 
    "logging", 
    "nextTick", 
    "showHOHangarNameSelectionWindow", 
    "typing", 
    "unlockNotifications"
  ]
}

### holiday_ops.gui.game_control.ho_tutorial_controller.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### holiday_ops.gui.game_control.ho_tutorial_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.Event"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.ho_tutorial_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.EventManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.EventManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.EventManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HOObjects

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

### holiday_ops.gui.game_control.ho_tutorial_controller.HO_TUTORIAL_NOTIFICATION_LOCK_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation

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

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.closeMainViewInProcess

- Kind: method
- Signature: (cls, isClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.getCurrentMenuName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.getCurrentObject

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.getNavigationState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.setCurrentMenuName

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.setObject

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundEvents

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

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager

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

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey

- Kind: method
- Signature: (self, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent

- Kind: method
- Signature: (self, eventKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.onEnterView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.onExitView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.playEvent

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setEnterViewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setFriendHangarState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setGiftMachineAnimState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setGiftMachineState

- Kind: method
- Signature: (cls, isShop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setHangarFilteredState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setHangarPlaceFriends

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setOverlayState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setRTPC

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setState

- Kind: method
- Signature: (cls, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setSwitch

- Kind: method
- Signature: (cls, group, switch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_HolidayOpsTutorialController__getCameraEvents", 
    "_HolidayOpsTutorialController__getCameraInitializeEvents", 
    "_HolidayOpsTutorialController__getEvents", 
    "_HolidayOpsTutorialController__onCameraSwitched", 
    "_HolidayOpsTutorialController__onEventStateChanged", 
    "_HolidayOpsTutorialController__onInterrupt", 
    "_HolidayOpsTutorialController__onNewCameraAdded", 
    "_HolidayOpsTutorialController__onSpaceCreate", 
    "_HolidayOpsTutorialController__onSpaceDestroy", 
    "_HolidayOpsTutorialController__setHangarNameSetToken", 
    "_HolidayOpsTutorialController__startTutorial", 
    "_HolidayOpsTutorialController__startTutorialIntroFlyby", 
    "_HolidayOpsTutorialController__subscribe", 
    "_HolidayOpsTutorialController__switchByCameraName", 
    "_HolidayOpsTutorialController__unsubscribe", 
    "_HolidayOpsTutorialController__updateState", 
    "_cameraManager", 
    "_guiLoader", 
    "_hangarSpace", 
    "_hoController", 
    "_isHolidayOpsSpace", 
    "_itemsCache", 
    "_overlay", 
    "_settingsCore", 
    "_storyModeCtrl", 
    "canStartTutorial", 
    "inProgress", 
    "markNameSelected", 
    "moveCameraToOverview", 
    "moveCameraToTop", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "resetCameraToObject", 
    "startIntro"
  ], 
  "bases": [
    "holiday_ops.skeletons.game_control.IHolidayOpsTutorialController"
  ]
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__getCameraEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__getCameraInitializeEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onCameraSwitched

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onEventStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onInterrupt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onNewCameraAdded

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onSpaceDestroy

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__setHangarNameSetToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__startTutorial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__startTutorialIntroFlyby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__subscribe

- Kind: method
- Signature: (handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__switchByCameraName

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__unsubscribe

- Kind: method
- Signature: (handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._cameraManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._isHolidayOpsSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.canStartTutorial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.inProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.markNameSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.moveCameraToOverview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.moveCameraToTop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.resetCameraToObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.startIntro

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace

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

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController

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

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController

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

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.canStartTutorial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.inProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.markNameSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.moveCameraToOverview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.moveCameraToTop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.resetCameraToObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.startIntro

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isActive", 
    "onStateChanged", 
    "setOverlayState", 
    "waitShow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController.setOverlayState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController.waitShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore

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

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController"
}

### holiday_ops.gui.game_control.ho_tutorial_controller.NewYearStorageKeys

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

### holiday_ops.gui.game_control.ho_tutorial_controller.TypeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CHANGE", 
    "WELCOME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.game_control.ho_tutorial_controller._INTRO_CAMERA_END

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.game_control.ho_tutorial_controller._INTRO_CAMERA_START

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.game_control.ho_tutorial_controller._logger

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

### holiday_ops.gui.game_control.ho_tutorial_controller.getHOGeneralConfig

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.game_control.ho_tutorial_controller.lockNotificationManager

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.game_control.ho_tutorial_controller.lockNotifications

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.game_control.ho_tutorial_controller.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.game_control.ho_tutorial_controller.showHOHangarNameSelectionWindow

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.game_control.ho_tutorial_controller.unlockNotifications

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

- holiday_ops.gui.game_control.ho_tutorial_controller.EventManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.EventManager.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.EventManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.EventManager.register (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.EventManager — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.EventManager.hasAnyListener (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.Event — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.Event.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.HOObjects — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsNavigation — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundEvents — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.onEnterView (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.onExitView (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.playEvent (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setEnterViewState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setFriendHangarState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setGiftMachineAnimState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setGiftMachineState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setHangarFilteredState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setHangarPlaceFriends (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setOverlayState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setRTPC (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager.setSwitch (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsSoundsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__getCameraEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__getCameraInitializeEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__getEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onCameraSwitched (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onEventStateChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onInterrupt (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onNewCameraAdded (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onSpaceCreate (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__onSpaceDestroy (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__setHangarNameSetToken (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__startTutorial (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__startTutorialIntroFlyby (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__subscribe (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__switchByCameraName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__unsubscribe (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._HolidayOpsTutorialController__updateState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._isHolidayOpsSpace (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.canStartTutorial (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.inProgress (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.markNameSelected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.moveCameraToOverview (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.moveCameraToTop (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.onConnected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.resetCameraToObject (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController.startIntro (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController._cameraManager (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.HolidayOpsTutorialController — INHERITS → holiday_ops.skeletons.game_control.IHolidayOpsTutorialController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.entitiesFactory (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.formatters (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.layoutManager (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.resourceManager (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.scale (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.systemLocale (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.tutorial (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.uiLogger (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader.windowsManager (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.destroy (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.inited (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.isPremium (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.space (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.spaceID (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.spacePath (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.canStartTutorial (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.inProgress (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.markNameSelected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.moveCameraToOverview (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.moveCameraToTop (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.resetCameraToObject (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController.startIntro (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IHolidayOpsTutorialController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController.setOverlayState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController.waitShow (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController.isActive (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IOverlayController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.applySetting (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.applySettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.getSetting (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.packSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.isReady (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.options (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore.storages (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.awardShown (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.exitQueue (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.filterMissions (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.getFirstMission (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.getNextMission (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.goToBattle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.goToHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.goToQueue (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isInPrb (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isMissionLocked (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.quitBattle (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.startBattleMusic (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.startMusic (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.stopMusic (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_METHOD → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.switchPrb (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isOnboarding (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.missions (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.needToShowAward (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.selectedMissionId (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.settings (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — DECLARES_PROPERTY → holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_tutorial_controller.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.NewYearStorageKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller.TypeView — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_tutorial_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.gui.game_control.ho_tutorial_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_tutorial_controller — IMPORTS → CGF (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_tutorial_controller — IMPORTS → cgf_components.hangar_camera_manager (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_tutorial_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_tutorial_controller — IMPORTS → logging (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_tutorial_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:34Z | runtime_introspection | Read-only REPL inventory: 262 symbols and 258 relationships.
