# last_stand.gui.impl.lobby.base_view runtime API

- Module: last_stand.gui.impl.lobby.base_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:11Z
- Symbols: 139
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.base_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BaseView", 
    "CachedBlur", 
    "EventDialogWindow", 
    "EventLobbyNotificationWindow", 
    "EventLobbyWindow", 
    "FullScreenDialogWindowWrapper", 
    "IAppLoader", 
    "IGlobalListener", 
    "ILSController", 
    "LobbyNotificationWindow", 
    "LobbyWindow", 
    "R", 
    "SwitcherPresenter", 
    "ViewComponent", 
    "ViewImpl", 
    "WindowLayer", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

### last_stand.gui.impl.lobby.base_view.BaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onClose", 
    "_onEventDisabled", 
    "_onLoading", 
    "_subscribe", 
    "_unsubscribe", 
    "lsCtrl", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.impl.lobby.base_view.BaseView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.BaseView"
}

### last_stand.gui.impl.lobby.base_view.BaseView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.BaseView"
}

### last_stand.gui.impl.lobby.base_view.BaseView._onEventDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.BaseView"
}

### last_stand.gui.impl.lobby.base_view.BaseView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.BaseView"
}

### last_stand.gui.impl.lobby.base_view.BaseView._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.BaseView"
}

### last_stand.gui.impl.lobby.base_view.BaseView._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.BaseView"
}

### last_stand.gui.impl.lobby.base_view.BaseView.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.BaseView"
}

### last_stand.gui.impl.lobby.base_view.CachedBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.base_view.CachedBlur._CachedBlur__updateRects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

### last_stand.gui.impl.lobby.base_view.CachedBlur.addRect

- Kind: method
- Signature: (self, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

### last_stand.gui.impl.lobby.base_view.CachedBlur.changeRect

- Kind: method
- Signature: (self, rectId, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

### last_stand.gui.impl.lobby.base_view.CachedBlur.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

### last_stand.gui.impl.lobby.base_view.CachedBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

### last_stand.gui.impl.lobby.base_view.CachedBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

### last_stand.gui.impl.lobby.base_view.CachedBlur.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

### last_stand.gui.impl.lobby.base_view.CachedBlur.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

### last_stand.gui.impl.lobby.base_view.CachedBlur.removeRect

- Kind: method
- Signature: (self, rectId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.CachedBlur"
}

### last_stand.gui.impl.lobby.base_view.EventDialogWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EventDialogWindow__appLoader", 
    "_EventDialogWindow__getContainerManager", 
    "_EventDialogWindow__onViewLoaded", 
    "_EventDialogWindow__resetBlur", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper"
  ]
}

### last_stand.gui.impl.lobby.base_view.EventDialogWindow._EventDialogWindow__getContainerManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventDialogWindow"
}

### last_stand.gui.impl.lobby.base_view.EventDialogWindow._EventDialogWindow__onViewLoaded

- Kind: method
- Signature: (self, _, pyView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventDialogWindow"
}

### last_stand.gui.impl.lobby.base_view.EventDialogWindow._EventDialogWindow__resetBlur

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventDialogWindow"
}

### last_stand.gui.impl.lobby.base_view.EventDialogWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventDialogWindow"
}

### last_stand.gui.impl.lobby.base_view.EventDialogWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventDialogWindow"
}

### last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EventLobbyNotificationWindow__appLoader", 
    "_EventLobbyNotificationWindow__onViewLoaded", 
    "_finalize", 
    "_initialize", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

### last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow._EventLobbyNotificationWindow__onViewLoaded

- Kind: method
- Signature: (self, _, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow"
}

### last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow"
}

### last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow"
}

### last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow"
}

### last_stand.gui.impl.lobby.base_view.EventLobbyWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventLobbyWindow__appLoader", 
    "_EventLobbyWindow__onViewLoaded", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### last_stand.gui.impl.lobby.base_view.EventLobbyWindow._EventLobbyWindow__onViewLoaded

- Kind: method
- Signature: (self, _, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventLobbyWindow"
}

### last_stand.gui.impl.lobby.base_view.EventLobbyWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventLobbyWindow"
}

### last_stand.gui.impl.lobby.base_view.EventLobbyWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.EventLobbyWindow"
}

### last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_FullScreenDialogWindowWrapper__NOTIFICATIONS_LOCK_KEY", 
    "_FullScreenDialogWindowWrapper__gui", 
    "_FullScreenDialogWindowWrapper__makeNotificationLockKey", 
    "_blur", 
    "_doBlur", 
    "_finalize", 
    "_initialize", 
    "_wrappedView", 
    "createIfNotExist", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper"
}

### last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper"
}

### last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper"
}

### last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper.createIfNotExist

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper"
}

### last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper"
}

### last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader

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

### last_stand.gui.impl.lobby.base_view.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IAppLoader"
}

### last_stand.gui.impl.lobby.base_view.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### last_stand.gui.impl.lobby.base_view.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IGlobalListener"
}

### last_stand.gui.impl.lobby.base_view.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IGlobalListener"
}

### last_stand.gui.impl.lobby.base_view.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IGlobalListener"
}

### last_stand.gui.impl.lobby.base_view.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.IGlobalListener"
}

### last_stand.gui.impl.lobby.base_view.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.base_view.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ILSController"
}

### last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LobbyNotificationWindow__appLoader", 
    "_LobbyNotificationWindow__initialParent", 
    "_getParent", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow"
}

### last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow"
}

### last_stand.gui.impl.lobby.base_view.LobbyWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LobbyWindow__appLoader", 
    "_LobbyWindow__gui", 
    "_LobbyWindow__loadedWindowPredicate", 
    "_getParent", 
    "getInstances"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### last_stand.gui.impl.lobby.base_view.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Kind: method
- Signature: (cls, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.LobbyWindow"
}

### last_stand.gui.impl.lobby.base_view.LobbyWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.LobbyWindow"
}

### last_stand.gui.impl.lobby.base_view.LobbyWindow.getInstances

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.LobbyWindow"
}

### last_stand.gui.impl.lobby.base_view.SwitcherPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onClose", 
    "_onEventDisabled", 
    "_onLoading", 
    "lsCtrl", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.impl.lobby.base_view.SwitcherPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.SwitcherPresenter"
}

### last_stand.gui.impl.lobby.base_view.SwitcherPresenter._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.SwitcherPresenter"
}

### last_stand.gui.impl.lobby.base_view.SwitcherPresenter._onEventDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.SwitcherPresenter"
}

### last_stand.gui.impl.lobby.base_view.SwitcherPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.SwitcherPresenter"
}

### last_stand.gui.impl.lobby.base_view.SwitcherPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.SwitcherPresenter"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewComponent"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### last_stand.gui.impl.lobby.base_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

### last_stand.gui.impl.lobby.base_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.base_view.ViewImpl"
}

### last_stand.gui.impl.lobby.base_view.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.base_view.BaseView — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.BaseView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.BaseView — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.BaseView._onClose (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.BaseView — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.BaseView._onEventDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.BaseView — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.BaseView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.BaseView — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.BaseView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.BaseView — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.BaseView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.BaseView — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.BaseView.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.BaseView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.BaseView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.CachedBlur — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.CachedBlur — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.CachedBlur.addRect (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.CachedBlur — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.CachedBlur.changeRect (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.CachedBlur — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.CachedBlur.disable (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.CachedBlur — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.CachedBlur.enable (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.CachedBlur — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.CachedBlur.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.CachedBlur — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.CachedBlur.removeRect (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.CachedBlur — DECLARES_PROPERTY → last_stand.gui.impl.lobby.base_view.CachedBlur.config (Runtime property descriptor)
- last_stand.gui.impl.lobby.base_view.CachedBlur — DECLARES_PROPERTY → last_stand.gui.impl.lobby.base_view.CachedBlur.enabled (Runtime property descriptor)
- last_stand.gui.impl.lobby.base_view.CachedBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.EventDialogWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.EventDialogWindow._EventDialogWindow__getContainerManager (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventDialogWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.EventDialogWindow._EventDialogWindow__onViewLoaded (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventDialogWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.EventDialogWindow._EventDialogWindow__resetBlur (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventDialogWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.EventDialogWindow._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventDialogWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.EventDialogWindow._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventDialogWindow — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogWindowWrapper (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow._EventLobbyNotificationWindow__onViewLoaded (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow.load (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventLobbyNotificationWindow — INHERITS → gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.EventLobbyWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.EventLobbyWindow._EventLobbyWindow__onViewLoaded (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventLobbyWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.EventLobbyWindow._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventLobbyWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.EventLobbyWindow._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.EventLobbyWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper.createIfNotExist (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper.stopWaiting (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper.wait (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.FullScreenDialogWindowWrapper — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.attachCursor (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.changeSpace (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.createBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.createLobby (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.destroyBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.destroyLobby (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.detachCursor (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.getApp (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.getAppStateID (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.getSpaceID (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.handleKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.showLobby (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IAppLoader.syncCursor (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ILSController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.base_view.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.base_view.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow._getParent (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow.load (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.LobbyNotificationWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.LobbyWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.LobbyWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.LobbyWindow._getParent (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.LobbyWindow — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.LobbyWindow.getInstances (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.LobbyWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.SwitcherPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.SwitcherPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.SwitcherPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.SwitcherPresenter._onClose (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.SwitcherPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.SwitcherPresenter._onEventDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.SwitcherPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.SwitcherPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.SwitcherPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.SwitcherPresenter.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.SwitcherPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.SwitcherPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.base_view.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.base_view.ViewComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.base_view.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.base_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.base_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.base_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.base_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.base_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:11Z | runtime_introspection | Read-only REPL inventory: 139 symbols and 148 relationships.
