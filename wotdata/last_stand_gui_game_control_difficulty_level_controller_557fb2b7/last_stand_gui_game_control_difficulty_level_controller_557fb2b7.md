# last_stand.gui.game_control.difficulty_level_controller runtime API

- Module: last_stand.gui.game_control.difficulty_level_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:01Z
- Symbols: 124
- Resources: 0

## Runtime symbols

### last_stand.gui.game_control.difficulty_level_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "AccountSettingsKeys", 
    "DifficultyLevel", 
    "DifficultyLevelController", 
    "DifficultyLevelToken", 
    "Event", 
    "EventManager", 
    "FUNCTIONAL_FLAG", 
    "IDifficultyLevelController", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILSController", 
    "LAST_STAND_QUEUE_TYPES", 
    "LastStandSquadEntity", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_TO_DIFFICULTY_LEVEL", 
    "TOKEN_DIFFICULTY_LEVEL_TO_QUEUE_TYPE", 
    "_Level", 
    "absolute_import", 
    "dependency", 
    "findFirst", 
    "g_clientUpdateManager", 
    "g_eventDispatcher", 
    "getFirstNewStatusUnlockLevel", 
    "ls_account_settings", 
    "namedtuple", 
    "prbEntityProperty", 
    "typing", 
    "viewvalues"
  ]
}

### last_stand.gui.game_control.difficulty_level_controller.AccountSettingsKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_DifficultyLevelController__setNewStatus", 
    "_getLevelInfo", 
    "_itemsCache", 
    "_onSyncTokensCompleted", 
    "fini", 
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "init", 
    "lsCtrl", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDequeued", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onPrbEntitySwitched", 
    "prbEntity", 
    "selectLevel"
  ], 
  "bases": [
    "last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController._DifficultyLevelController__setNewStatus

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController._getLevelInfo

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController._onSyncTokensCompleted

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getCurrentQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getLastSelectedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getLevelInfo

- Kind: method
- Signature: (self, levelNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getLevelsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getSelectedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.selectLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelToken

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCESS_REQUIRED", 
    "ALL_LEVELS", 
    "ALWAYS_AVIABLED", 
    "EASY", 
    "HARD", 
    "MEDIUM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.game_control.difficulty_level_controller.Event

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

### last_stand.gui.game_control.difficulty_level_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.Event"
}

### last_stand.gui.game_control.difficulty_level_controller.EventManager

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

### last_stand.gui.game_control.difficulty_level_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.EventManager"
}

### last_stand.gui.game_control.difficulty_level_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.EventManager"
}

### last_stand.gui.game_control.difficulty_level_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.EventManager"
}

### last_stand.gui.game_control.difficulty_level_controller.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getCurrentQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getLastSelectedLevel

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getLevelInfo

- Kind: method
- Signature: (self, levelNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getLevelsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getSelectedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.selectLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController"
}

### last_stand.gui.game_control.difficulty_level_controller.IGlobalListener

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

### last_stand.gui.game_control.difficulty_level_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IGlobalListener"
}

### last_stand.gui.game_control.difficulty_level_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IGlobalListener"
}

### last_stand.gui.game_control.difficulty_level_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IGlobalListener"
}

### last_stand.gui.game_control.difficulty_level_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IGlobalListener"
}

### last_stand.gui.game_control.difficulty_level_controller.IItemsCache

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

### last_stand.gui.game_control.difficulty_level_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IItemsCache"
}

### last_stand.gui.game_control.difficulty_level_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IItemsCache"
}

### last_stand.gui.game_control.difficulty_level_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IItemsCache"
}

### last_stand.gui.game_control.difficulty_level_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IItemsCache"
}

### last_stand.gui.game_control.difficulty_level_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IItemsCache"
}

### last_stand.gui.game_control.difficulty_level_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IItemsCache"
}

### last_stand.gui.game_control.difficulty_level_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.IItemsCache"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController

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

### last_stand.gui.game_control.difficulty_level_controller.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.ILSController"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_LastStandSquadEntity__createUnitLeaveMeta", 
    "_LastStandSquadEntity__difficultyLevelCtrl", 
    "_LastStandSquadEntity__getLeaveSquadBuilder", 
    "_LastStandSquadEntity__showBuilderDialog", 
    "_LastStandSquadEntity__showEventDisabledDialog", 
    "_LastStandSquadEntity__updateQueueTypeFromUnit", 
    "_LastStandSquadEntity__updateVehiclesWatcher", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_goToHangar", 
    "_onInventoryVehiclesUpdated", 
    "_onLevelsInfoReady", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_setDifficultyLevel", 
    "_showUnitActionNames", 
    "_updateEntityType", 
    "currentQueueType", 
    "doAction", 
    "doBattleQueue", 
    "eventsCache", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "init", 
    "leave", 
    "loadHangar", 
    "lobbyContext", 
    "lsCtrl", 
    "lsVehicleCtrl", 
    "prbEntity", 
    "setReserve", 
    "showDialog", 
    "storage", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity"
  ]
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__createUnitLeaveMeta

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__getLeaveSquadBuilder

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__showBuilderDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__showEventDisabledDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__updateQueueTypeFromUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__updateVehiclesWatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._onInventoryVehiclesUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._onLevelsInfoReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._onServerSettingChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._onUnitMemberVehiclesChanged

- Kind: method
- Signature: (self, accoundDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._setDifficultyLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._updateEntityType

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.currentQueueType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.doBattleQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.loadHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.setReserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.showDialog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitExtraChanged

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitPlayerRemoved

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitVehicleChanged

- Kind: method
- Signature: (self, dbID, vehInvID, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity"
}

### last_stand.gui.game_control.difficulty_level_controller.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.game_control.difficulty_level_controller.TOKEN_DIFFICULTY_LEVEL_TO_QUEUE_TYPE

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### last_stand.gui.game_control.difficulty_level_controller._Level

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_Level(queueType, level, isUnlock)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isUnlock", 
    "level", 
    "queueType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand.gui.game_control.difficulty_level_controller._Level._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller._Level"
}

### last_stand.gui.game_control.difficulty_level_controller._Level._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _Level object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller._Level"
}

### last_stand.gui.game_control.difficulty_level_controller._Level._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _Level object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller._Level"
}

### last_stand.gui.game_control.difficulty_level_controller._Level.isUnlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller._Level"
}

### last_stand.gui.game_control.difficulty_level_controller._Level.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller._Level"
}

### last_stand.gui.game_control.difficulty_level_controller._Level.queueType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.difficulty_level_controller._Level"
}

### last_stand.gui.game_control.difficulty_level_controller.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.difficulty_level_controller.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### last_stand.gui.game_control.difficulty_level_controller.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### last_stand.gui.game_control.difficulty_level_controller.getFirstNewStatusUnlockLevel

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.difficulty_level_controller.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.game_control.difficulty_level_controller.prbEntityProperty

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

### last_stand.gui.game_control.difficulty_level_controller.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- last_stand.gui.game_control.difficulty_level_controller.AccountSettingsKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController._DifficultyLevelController__setNewStatus (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController._getLevelInfo (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController._onSyncTokensCompleted (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.fini (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.init (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onDequeued (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onLobbyInited (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onLobbyStarted (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — DECLARES_PROPERTY → last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController.prbEntity (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelController — INHERITS → last_stand.skeletons.difficulty_level_controller.IDifficultyLevelController (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevelToken — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.DifficultyLevel — INHERITS → enum.IntEnum (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.EventManager — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.EventManager.clear (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.EventManager — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.EventManager.register (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.EventManager — DECLARES_PROPERTY → last_stand.gui.game_control.difficulty_level_controller.EventManager.hasAnyListener (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.Event — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.Event.clear (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IDifficultyLevelController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.IItemsCache — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IItemsCache — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IItemsCache — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IItemsCache — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.IItemsCache — DECLARES_PROPERTY → last_stand.gui.game_control.difficulty_level_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.IItemsCache — DECLARES_PROPERTY → last_stand.gui.game_control.difficulty_level_controller.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.IItemsCache — DECLARES_PROPERTY → last_stand.gui.game_control.difficulty_level_controller.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — DECLARES_PROPERTY → last_stand.gui.game_control.difficulty_level_controller.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__createUnitLeaveMeta (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__getLeaveSquadBuilder (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__showBuilderDialog (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__showEventDisabledDialog (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__updateQueueTypeFromUnit (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._LastStandSquadEntity__updateVehiclesWatcher (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._createActionsHandler (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._createScheduler (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._goToHangar (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._onLevelsInfoReady (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._onServerSettingChanged (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._setDifficultyLevel (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._updateEntityType (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.doAction (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.doBattleQueue (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.fini (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.getQueueType (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.init (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.leave (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.loadHangar (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.setReserve (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.showDialog (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_PROPERTY → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity._showUnitActionNames (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_PROPERTY → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.currentQueueType (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — DECLARES_PROPERTY → last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity.prbEntity (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller.LastStandSquadEntity — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.QUEUE_TYPE — INHERITS → constants.QUEUE_TYPE (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.QUEUE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller._Level — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller._Level._asdict (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller._Level — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller._Level._make (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller._Level — DECLARES_METHOD → last_stand.gui.game_control.difficulty_level_controller._Level._replace (Runtime class dictionary)
- last_stand.gui.game_control.difficulty_level_controller._Level — DECLARES_PROPERTY → last_stand.gui.game_control.difficulty_level_controller._Level.isUnlock (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller._Level — DECLARES_PROPERTY → last_stand.gui.game_control.difficulty_level_controller._Level.level (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller._Level — DECLARES_PROPERTY → last_stand.gui.game_control.difficulty_level_controller._Level.queueType (Runtime property descriptor)
- last_stand.gui.game_control.difficulty_level_controller._Level — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- last_stand.gui.game_control.difficulty_level_controller — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- last_stand.gui.game_control.difficulty_level_controller — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- last_stand.gui.game_control.difficulty_level_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.game_control.difficulty_level_controller — IMPORTS → last_stand.gui.ls_account_settings (Runtime module namespace reference)
- last_stand.gui.game_control.difficulty_level_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:01Z | runtime_introspection | Read-only REPL inventory: 124 symbols and 128 relationships.
