# story_mode.gui.app_loader.observers runtime API

- Module: story_mode.gui.app_loader.observers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:24Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### story_mode.gui.app_loader.observers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BattleLoadingObserver", 
    "BattlePageObserver", 
    "GameplayStateID", 
    "IAppLoader", 
    "IS_ONBOARDING_SEAMLESS_MISSION_CHANGING_ON", 
    "IStoryModeController", 
    "StoryModeBattlePageObserver", 
    "StoryModeObserverPredicate", 
    "StoryModeSwitchToBattleObserver", 
    "StoryModeSwitchToLobbyObserver", 
    "SwitchToBattleObserver", 
    "SwitchToLobbyObserver", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "absolute_import", 
    "dependency", 
    "getStoryModeBattle", 
    "isInStoryModeBattle", 
    "preInit", 
    "registerBattleObserverOverrideHandler", 
    "registerObservers", 
    "typing"
  ]
}

### story_mode.gui.app_loader.observers.BattleLoadingObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.BattleStateResetObserver"
  ]
}

### story_mode.gui.app_loader.observers.BattleLoadingObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.BattleLoadingObserver"
}

### story_mode.gui.app_loader.observers.BattlePageObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

### story_mode.gui.app_loader.observers.BattlePageObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.BattlePageObserver"
}

### story_mode.gui.app_loader.observers.BattlePageObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.BattlePageObserver"
}

### story_mode.gui.app_loader.observers.GameplayStateID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "ACCOUNT", 
    "ACCOUNT_ENTERING", 
    "ACCOUNT_EXITING", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ENTERING", 
    "AVATAR_EXITING", 
    "AVATAR_SHOW_GUI", 
    "BATTLE", 
    "BATTLE_REPLAY", 
    "BATTLE_REPLAY_FINISHED", 
    "BATTLE_REPLAY_LOADING", 
    "BATTLE_REPLAY_NEXT", 
    "BATTLE_REPLAY_PLAYING", 
    "BATTLE_REPLAY_REWIND", 
    "BATTLE_REPLAY_STARTING", 
    "BATTLE_REPLAY_VERSION_DIFFERS", 
    "LOGIN", 
    "OFFLINE", 
    "ONLINE", 
    "PREBATTLE", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_LOADING", 
    "SERVER_REPLAY_ENTERING", 
    "SERVER_REPLAY_EXITING", 
    "SYNCHRONIZATION", 
    "WAITING_MAIN_LOOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.app_loader.observers.IAppLoader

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

### story_mode.gui.app_loader.observers.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

### story_mode.gui.app_loader.observers.IS_ONBOARDING_SEAMLESS_MISSION_CHANGING_ON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### story_mode.gui.app_loader.observers.IStoryModeController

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

### story_mode.gui.app_loader.observers.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

### story_mode.gui.app_loader.observers.StoryModeBattlePageObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_storyModeCtrl", 
    "onExitState"
  ], 
  "bases": [
    "gui.app_loader.observers.BattlePageObserver"
  ]
}

### story_mode.gui.app_loader.observers.StoryModeBattlePageObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.StoryModeBattlePageObserver"
}

### story_mode.gui.app_loader.observers.StoryModeObserverPredicate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_storyModeCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_createBattle", 
    "_destroyLobby", 
    "_storyModeCtrl"
  ], 
  "bases": [
    "gui.app_loader.observers.SwitchToBattleObserver"
  ]
}

### story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver._createBattle

- Kind: method
- Signature: (self, arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver"
}

### story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver._destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver"
}

### story_mode.gui.app_loader.observers.StoryModeSwitchToLobbyObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createLobby", 
    "_storyModeCtrl"
  ], 
  "bases": [
    "gui.app_loader.observers.SwitchToLobbyObserver"
  ]
}

### story_mode.gui.app_loader.observers.StoryModeSwitchToLobbyObserver._createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.StoryModeSwitchToLobbyObserver"
}

### story_mode.gui.app_loader.observers.SwitchToBattleObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_createBattle", 
    "_destroyLobby", 
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.BattleStateResetObserver"
  ]
}

### story_mode.gui.app_loader.observers.SwitchToBattleObserver._createBattle

- Kind: method
- Signature: (self, arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.SwitchToBattleObserver"
}

### story_mode.gui.app_loader.observers.SwitchToBattleObserver._destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.SwitchToBattleObserver"
}

### story_mode.gui.app_loader.observers.SwitchToBattleObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.SwitchToBattleObserver"
}

### story_mode.gui.app_loader.observers.SwitchToLobbyObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_createLobby", 
    "_doCreate", 
    "_triggerID", 
    "getStateIDs", 
    "onStateChanged"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

### story_mode.gui.app_loader.observers.SwitchToLobbyObserver._createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.SwitchToLobbyObserver"
}

### story_mode.gui.app_loader.observers.SwitchToLobbyObserver.getStateIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.SwitchToLobbyObserver"
}

### story_mode.gui.app_loader.observers.SwitchToLobbyObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.app_loader.observers.SwitchToLobbyObserver"
}

### story_mode.gui.app_loader.observers.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.app_loader.observers.ViewKey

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

### story_mode.gui.app_loader.observers.getStoryModeBattle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.app_loader.observers.isInStoryModeBattle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.app_loader.observers.preInit

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.app_loader.observers.registerBattleObserverOverrideHandler

- Kind: function
- Signature: (handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.app_loader.observers.registerObservers

- Kind: function
- Signature: (proxy)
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

- story_mode.gui.app_loader.observers.BattleLoadingObserver — DECLARES_METHOD → story_mode.gui.app_loader.observers.BattleLoadingObserver.onEnterState (Runtime class dictionary)
- story_mode.gui.app_loader.observers.BattleLoadingObserver — INHERITS → gui.app_loader.observers.BattleStateResetObserver (Runtime class __bases__)
- story_mode.gui.app_loader.observers.BattlePageObserver — DECLARES_METHOD → story_mode.gui.app_loader.observers.BattlePageObserver.onEnterState (Runtime class dictionary)
- story_mode.gui.app_loader.observers.BattlePageObserver — DECLARES_METHOD → story_mode.gui.app_loader.observers.BattlePageObserver.onExitState (Runtime class dictionary)
- story_mode.gui.app_loader.observers.BattlePageObserver — INHERITS → gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- story_mode.gui.app_loader.observers.GameplayStateID — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.attachCursor (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.changeSpace (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.createBattle (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.createLobby (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.destroyBattle (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.destroyLobby (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.detachCursor (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.fini (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.getApp (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.getAppStateID (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.getDefBattleApp (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.getSpaceID (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.getWaitingWorker (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.handleKey (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.init (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.showLobby (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.switchAccountEntity (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — DECLARES_METHOD → story_mode.gui.app_loader.observers.IAppLoader.syncCursor (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_METHOD → story_mode.gui.app_loader.observers.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.app_loader.observers.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.app_loader.observers.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.app_loader.observers.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.app_loader.observers.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.app_loader.observers.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.app_loader.observers.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.app_loader.observers.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.app_loader.observers.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.app_loader.observers.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.app_loader.observers.StoryModeBattlePageObserver — DECLARES_METHOD → story_mode.gui.app_loader.observers.StoryModeBattlePageObserver.onExitState (Runtime class dictionary)
- story_mode.gui.app_loader.observers.StoryModeBattlePageObserver — INHERITS → gui.app_loader.observers.BattlePageObserver (Runtime class __bases__)
- story_mode.gui.app_loader.observers.StoryModeObserverPredicate — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver — DECLARES_METHOD → story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver._createBattle (Runtime class dictionary)
- story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver — DECLARES_METHOD → story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver._destroyLobby (Runtime class dictionary)
- story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver — INHERITS → gui.app_loader.observers.SwitchToBattleObserver (Runtime class __bases__)
- story_mode.gui.app_loader.observers.StoryModeSwitchToLobbyObserver — DECLARES_METHOD → story_mode.gui.app_loader.observers.StoryModeSwitchToLobbyObserver._createLobby (Runtime class dictionary)
- story_mode.gui.app_loader.observers.StoryModeSwitchToLobbyObserver — INHERITS → gui.app_loader.observers.SwitchToLobbyObserver (Runtime class __bases__)
- story_mode.gui.app_loader.observers.SwitchToBattleObserver — DECLARES_METHOD → story_mode.gui.app_loader.observers.SwitchToBattleObserver._createBattle (Runtime class dictionary)
- story_mode.gui.app_loader.observers.SwitchToBattleObserver — DECLARES_METHOD → story_mode.gui.app_loader.observers.SwitchToBattleObserver._destroyLobby (Runtime class dictionary)
- story_mode.gui.app_loader.observers.SwitchToBattleObserver — DECLARES_METHOD → story_mode.gui.app_loader.observers.SwitchToBattleObserver.onEnterState (Runtime class dictionary)
- story_mode.gui.app_loader.observers.SwitchToBattleObserver — INHERITS → gui.app_loader.observers.BattleStateResetObserver (Runtime class __bases__)
- story_mode.gui.app_loader.observers.SwitchToLobbyObserver — DECLARES_METHOD → story_mode.gui.app_loader.observers.SwitchToLobbyObserver._createLobby (Runtime class dictionary)
- story_mode.gui.app_loader.observers.SwitchToLobbyObserver — DECLARES_METHOD → story_mode.gui.app_loader.observers.SwitchToLobbyObserver.getStateIDs (Runtime class dictionary)
- story_mode.gui.app_loader.observers.SwitchToLobbyObserver — DECLARES_METHOD → story_mode.gui.app_loader.observers.SwitchToLobbyObserver.onStateChanged (Runtime class dictionary)
- story_mode.gui.app_loader.observers.SwitchToLobbyObserver — INHERITS → gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- story_mode.gui.app_loader.observers.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.app_loader.observers.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.app_loader.observers.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- story_mode.gui.app_loader.observers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.gui.app_loader.observers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:24Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 89 relationships.
