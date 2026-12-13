# gui.app_loader.loader runtime API

- Module: gui.app_loader.loader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:04Z
- Symbols: 123
- Resources: 0

## Runtime symbols

### gui.app_loader.loader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "AppLoader", 
    "ApplicationStateID", 
    "Event", 
    "GameplayStatesObserver", 
    "IAppFactory", 
    "IAppLoader", 
    "IGlobalSpace", 
    "IWaitingWorker", 
    "_CTRL_FLAG", 
    "_EmptyFactory", 
    "_EmptyWaitingWorker", 
    "_logger", 
    "events", 
    "g_eventBus", 
    "logging", 
    "spaces", 
    "typing"
  ]
}

### gui.app_loader.loader.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.app_loader.loader.AppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_AppLoader__getCreatedApps", 
    "_AppLoader__onAppDestroyed", 
    "_AppLoader__onAppInitialized", 
    "_AppLoader__onAppInitializing", 
    "_AppLoader__updateSpace", 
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
    "setupSpace", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "skeletons.gui.app_loader.IAppLoader"
  ]
}

### gui.app_loader.loader.AppLoader._AppLoader__getCreatedApps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader._AppLoader__onAppDestroyed

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader._AppLoader__onAppInitialized

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader._AppLoader__onAppInitializing

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader._AppLoader__updateSpace

- Kind: method
- Signature: (self, newSpace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.setupSpace

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.AppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.AppLoader"
}

### gui.app_loader.loader.ApplicationStateID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "INITIALIZED", 
    "INITIALIZING", 
    "NOT_CREATED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.loader.GameplayStatesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_GameplayStatesObserver__clearTracker", 
    "_GameplayStatesObserver__proxy", 
    "_GameplayStatesObserver__tracker", 
    "fini", 
    "gameplay", 
    "getStateIDs", 
    "init", 
    "isObservingState", 
    "onStateChanged"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.app_loader.loader.GameplayStatesObserver._GameplayStatesObserver__clearTracker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.GameplayStatesObserver"
}

### gui.app_loader.loader.GameplayStatesObserver.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.GameplayStatesObserver"
}

### gui.app_loader.loader.GameplayStatesObserver.getStateIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.GameplayStatesObserver"
}

### gui.app_loader.loader.GameplayStatesObserver.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.GameplayStatesObserver"
}

### gui.app_loader.loader.GameplayStatesObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.GameplayStatesObserver"
}

### gui.app_loader.loader.GameplayStatesObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.GameplayStatesObserver"
}

### gui.app_loader.loader.IAppFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "createBattle", 
    "createLobby", 
    "destroy", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "getApp", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getWaitingWorker", 
    "goToBattleLoading", 
    "goToBattlePage", 
    "goToLobby", 
    "goToLogin", 
    "handleKey", 
    "hasApp", 
    "hideBattle", 
    "hideLobby", 
    "loadBattlePage", 
    "reloadLobbyPackages", 
    "showBattle", 
    "showLobby", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.loader.IAppFactory.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.createBattle

- Kind: method
- Signature: (self, arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.goToBattleLoading

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.goToBattlePage

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.goToLobby

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.goToLogin

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.hasApp

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.hideBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.hideLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.loadBattlePage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.reloadLobbyPackages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.showBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppFactory.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppFactory"
}

### gui.app_loader.loader.IAppLoader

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

### gui.app_loader.loader.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IAppLoader"
}

### gui.app_loader.loader.IGlobalSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fini", 
    "getSpaceID", 
    "hideGUI", 
    "init", 
    "setup", 
    "showGUI", 
    "update", 
    "updateGUI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.loader.IGlobalSpace.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IGlobalSpace"
}

### gui.app_loader.loader.IGlobalSpace.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IGlobalSpace"
}

### gui.app_loader.loader.IGlobalSpace.hideGUI

- Kind: method
- Signature: (self, appFactory, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IGlobalSpace"
}

### gui.app_loader.loader.IGlobalSpace.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IGlobalSpace"
}

### gui.app_loader.loader.IGlobalSpace.setup

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IGlobalSpace"
}

### gui.app_loader.loader.IGlobalSpace.showGUI

- Kind: method
- Signature: (self, appFactory, appNS, appState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IGlobalSpace"
}

### gui.app_loader.loader.IGlobalSpace.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IGlobalSpace"
}

### gui.app_loader.loader.IGlobalSpace.updateGUI

- Kind: method
- Signature: (self, appFactory, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IGlobalSpace"
}

### gui.app_loader.loader.IWaitingWorker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "cancelCallback", 
    "close", 
    "getSuspendedWaitingTask", 
    "getWaitingTask", 
    "getWaitingView", 
    "hide", 
    "isResumeLocked", 
    "isSuspended", 
    "isWaitingShown", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.loader.IWaitingWorker.cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

### gui.app_loader.loader.IWaitingWorker.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

### gui.app_loader.loader.IWaitingWorker.getSuspendedWaitingTask

- Kind: method
- Signature: (self, messageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

### gui.app_loader.loader.IWaitingWorker.getWaitingTask

- Kind: method
- Signature: (self, messageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

### gui.app_loader.loader.IWaitingWorker.getWaitingView

- Kind: method
- Signature: (self, isBlocking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

### gui.app_loader.loader.IWaitingWorker.hide

- Kind: method
- Signature: (self, messageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

### gui.app_loader.loader.IWaitingWorker.isResumeLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

### gui.app_loader.loader.IWaitingWorker.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

### gui.app_loader.loader.IWaitingWorker.isWaitingShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

### gui.app_loader.loader.IWaitingWorker.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

### gui.app_loader.loader.IWaitingWorker.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

### gui.app_loader.loader.IWaitingWorker.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

### gui.app_loader.loader.IWaitingWorker.snapshort

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

### gui.app_loader.loader.IWaitingWorker.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader.IWaitingWorker"
}

### gui.app_loader.loader._CTRL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AIMING_ENABLED", 
    "CURSOR_ATTACHED", 
    "CURSOR_DETACHED", 
    "CURSOR_VISIBLE", 
    "GUI_ENABLED", 
    "MOVING_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.loader._EmptyFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getWaitingWorker"
  ], 
  "bases": [
    "skeletons.gui.app_loader.IAppFactory"
  ]
}

### gui.app_loader.loader._EmptyFactory.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader._EmptyFactory"
}

### gui.app_loader.loader._EmptyWaitingWorker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "cancelCallback", 
    "close", 
    "getSuspendedWaitingTask", 
    "getWaitingTask", 
    "getWaitingView", 
    "hide", 
    "isResumeLocked", 
    "isSuspended", 
    "isWaitingShown", 
    "resume", 
    "rollback", 
    "show", 
    "suspend"
  ], 
  "bases": [
    "skeletons.gui.app_loader.IWaitingWorker"
  ]
}

### gui.app_loader.loader._EmptyWaitingWorker.cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

### gui.app_loader.loader._EmptyWaitingWorker.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

### gui.app_loader.loader._EmptyWaitingWorker.getSuspendedWaitingTask

- Kind: method
- Signature: (self, messageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

### gui.app_loader.loader._EmptyWaitingWorker.getWaitingTask

- Kind: method
- Signature: (self, messageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

### gui.app_loader.loader._EmptyWaitingWorker.getWaitingView

- Kind: method
- Signature: (self, isBlocking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

### gui.app_loader.loader._EmptyWaitingWorker.hide

- Kind: method
- Signature: (self, messageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

### gui.app_loader.loader._EmptyWaitingWorker.isResumeLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

### gui.app_loader.loader._EmptyWaitingWorker.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

### gui.app_loader.loader._EmptyWaitingWorker.isWaitingShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

### gui.app_loader.loader._EmptyWaitingWorker.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

### gui.app_loader.loader._EmptyWaitingWorker.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

### gui.app_loader.loader._EmptyWaitingWorker.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

### gui.app_loader.loader._EmptyWaitingWorker.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.loader._EmptyWaitingWorker"
}

### gui.app_loader.loader._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader._AppLoader__getCreatedApps (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader._AppLoader__onAppDestroyed (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader._AppLoader__onAppInitialized (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader._AppLoader__onAppInitializing (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader._AppLoader__updateSpace (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.attachCursor (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.changeSpace (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.createBattle (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.createLobby (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.destroyBattle (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.destroyLobby (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.detachCursor (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.fini (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.getApp (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.getAppStateID (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.getDefBattleApp (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.getSpaceID (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.getWaitingWorker (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.handleKey (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.init (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.setupSpace (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.showLobby (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.switchAccountEntity (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — DECLARES_METHOD → gui.app_loader.loader.AppLoader.syncCursor (Runtime class dictionary)
- gui.app_loader.loader.AppLoader — INHERITS → skeletons.gui.app_loader.IAppLoader (Runtime class __bases__)
- gui.app_loader.loader.ApplicationStateID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.loader.GameplayStatesObserver — DECLARES_METHOD → gui.app_loader.loader.GameplayStatesObserver._GameplayStatesObserver__clearTracker (Runtime class dictionary)
- gui.app_loader.loader.GameplayStatesObserver — DECLARES_METHOD → gui.app_loader.loader.GameplayStatesObserver.fini (Runtime class dictionary)
- gui.app_loader.loader.GameplayStatesObserver — DECLARES_METHOD → gui.app_loader.loader.GameplayStatesObserver.getStateIDs (Runtime class dictionary)
- gui.app_loader.loader.GameplayStatesObserver — DECLARES_METHOD → gui.app_loader.loader.GameplayStatesObserver.init (Runtime class dictionary)
- gui.app_loader.loader.GameplayStatesObserver — DECLARES_METHOD → gui.app_loader.loader.GameplayStatesObserver.isObservingState (Runtime class dictionary)
- gui.app_loader.loader.GameplayStatesObserver — DECLARES_METHOD → gui.app_loader.loader.GameplayStatesObserver.onStateChanged (Runtime class dictionary)
- gui.app_loader.loader.GameplayStatesObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.attachCursor (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.createBattle (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.createLobby (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.destroy (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.destroyBattle (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.destroyLobby (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.detachCursor (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.getApp (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.getDefBattleApp (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.getDefLobbyApp (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.getWaitingWorker (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.goToBattleLoading (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.goToBattlePage (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.goToLobby (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.goToLogin (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.handleKey (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.hasApp (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.hideBattle (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.hideLobby (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.loadBattlePage (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.reloadLobbyPackages (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.showBattle (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.showLobby (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — DECLARES_METHOD → gui.app_loader.loader.IAppFactory.syncCursor (Runtime class dictionary)
- gui.app_loader.loader.IAppFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.attachCursor (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.changeSpace (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.createBattle (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.createLobby (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.detachCursor (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.fini (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.getApp (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.handleKey (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.init (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.showLobby (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — DECLARES_METHOD → gui.app_loader.loader.IAppLoader.syncCursor (Runtime class dictionary)
- gui.app_loader.loader.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.loader.IGlobalSpace — DECLARES_METHOD → gui.app_loader.loader.IGlobalSpace.fini (Runtime class dictionary)
- gui.app_loader.loader.IGlobalSpace — DECLARES_METHOD → gui.app_loader.loader.IGlobalSpace.getSpaceID (Runtime class dictionary)
- gui.app_loader.loader.IGlobalSpace — DECLARES_METHOD → gui.app_loader.loader.IGlobalSpace.hideGUI (Runtime class dictionary)
- gui.app_loader.loader.IGlobalSpace — DECLARES_METHOD → gui.app_loader.loader.IGlobalSpace.init (Runtime class dictionary)
- gui.app_loader.loader.IGlobalSpace — DECLARES_METHOD → gui.app_loader.loader.IGlobalSpace.setup (Runtime class dictionary)
- gui.app_loader.loader.IGlobalSpace — DECLARES_METHOD → gui.app_loader.loader.IGlobalSpace.showGUI (Runtime class dictionary)
- gui.app_loader.loader.IGlobalSpace — DECLARES_METHOD → gui.app_loader.loader.IGlobalSpace.update (Runtime class dictionary)
- gui.app_loader.loader.IGlobalSpace — DECLARES_METHOD → gui.app_loader.loader.IGlobalSpace.updateGUI (Runtime class dictionary)
- gui.app_loader.loader.IGlobalSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.loader.IWaitingWorker — DECLARES_METHOD → gui.app_loader.loader.IWaitingWorker.cancelCallback (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker — DECLARES_METHOD → gui.app_loader.loader.IWaitingWorker.close (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker — DECLARES_METHOD → gui.app_loader.loader.IWaitingWorker.getSuspendedWaitingTask (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker — DECLARES_METHOD → gui.app_loader.loader.IWaitingWorker.getWaitingTask (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker — DECLARES_METHOD → gui.app_loader.loader.IWaitingWorker.getWaitingView (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker — DECLARES_METHOD → gui.app_loader.loader.IWaitingWorker.hide (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker — DECLARES_METHOD → gui.app_loader.loader.IWaitingWorker.isResumeLocked (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker — DECLARES_METHOD → gui.app_loader.loader.IWaitingWorker.isSuspended (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker — DECLARES_METHOD → gui.app_loader.loader.IWaitingWorker.isWaitingShown (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker — DECLARES_METHOD → gui.app_loader.loader.IWaitingWorker.resume (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker — DECLARES_METHOD → gui.app_loader.loader.IWaitingWorker.rollback (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker — DECLARES_METHOD → gui.app_loader.loader.IWaitingWorker.show (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker — DECLARES_METHOD → gui.app_loader.loader.IWaitingWorker.snapshort (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker — DECLARES_METHOD → gui.app_loader.loader.IWaitingWorker.suspend (Runtime class dictionary)
- gui.app_loader.loader.IWaitingWorker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.loader._CTRL_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.loader._EmptyFactory — DECLARES_METHOD → gui.app_loader.loader._EmptyFactory.getWaitingWorker (Runtime class dictionary)
- gui.app_loader.loader._EmptyFactory — INHERITS → skeletons.gui.app_loader.IAppFactory (Runtime class __bases__)
- gui.app_loader.loader._EmptyWaitingWorker — DECLARES_METHOD → gui.app_loader.loader._EmptyWaitingWorker.cancelCallback (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker — DECLARES_METHOD → gui.app_loader.loader._EmptyWaitingWorker.close (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker — DECLARES_METHOD → gui.app_loader.loader._EmptyWaitingWorker.getSuspendedWaitingTask (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker — DECLARES_METHOD → gui.app_loader.loader._EmptyWaitingWorker.getWaitingTask (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker — DECLARES_METHOD → gui.app_loader.loader._EmptyWaitingWorker.getWaitingView (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker — DECLARES_METHOD → gui.app_loader.loader._EmptyWaitingWorker.hide (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker — DECLARES_METHOD → gui.app_loader.loader._EmptyWaitingWorker.isResumeLocked (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker — DECLARES_METHOD → gui.app_loader.loader._EmptyWaitingWorker.isSuspended (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker — DECLARES_METHOD → gui.app_loader.loader._EmptyWaitingWorker.isWaitingShown (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker — DECLARES_METHOD → gui.app_loader.loader._EmptyWaitingWorker.resume (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker — DECLARES_METHOD → gui.app_loader.loader._EmptyWaitingWorker.rollback (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker — DECLARES_METHOD → gui.app_loader.loader._EmptyWaitingWorker.show (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker — DECLARES_METHOD → gui.app_loader.loader._EmptyWaitingWorker.suspend (Runtime class dictionary)
- gui.app_loader.loader._EmptyWaitingWorker — INHERITS → skeletons.gui.app_loader.IWaitingWorker (Runtime class __bases__)
- gui.app_loader.loader — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.app_loader.loader — IMPORTS → Event (Runtime module namespace reference)
- gui.app_loader.loader — IMPORTS → gui.app_loader.spaces (Runtime module namespace reference)
- gui.app_loader.loader — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.app_loader.loader — IMPORTS → logging (Runtime module namespace reference)
- gui.app_loader.loader — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:42Z | runtime_introspection | Read-only REPL inventory: 123 symbols and 126 relationships.
