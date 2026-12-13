# gui.Scaleform.daapi.view.lobby.DemonstratorWindow runtime API

- Module: gui.Scaleform.daapi.view.lobby.DemonstratorWindow
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:58Z
- Symbols: 144
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "ArenaType", 
    "ArenasCache", 
    "BATTLE_TEMPLATES", 
    "BATTLE_TO_VEHICLE_LEVELS", 
    "BATTLE_TYPES", 
    "DemonstratorWindow", 
    "DemonstratorWindowMeta", 
    "GAME", 
    "GAMEPLAY", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "ListDAAPIDataProvider", 
    "MapListDataProvider", 
    "PrbAction", 
    "R", 
    "SPAWNS", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "division", 
    "g_currentVehicle", 
    "g_prbLoader", 
    "gameplay_ctx", 
    "int2roman", 
    "isDemonstratorExpert", 
    "itemgetter", 
    "lfilter", 
    "logging", 
    "old_div", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ArenasCache__getPointsList", 
    "cache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache._ArenasCache__getPointsList

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache.cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BOT2", 
    "BOT3", 
    "MID3", 
    "TOP1", 
    "TOP2", 
    "TOP3", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_DemonstratorWindow__addListeners", 
    "_DemonstratorWindow__availableBattleTypes", 
    "_DemonstratorWindow__disableBattleButton", 
    "_DemonstratorWindow__enableBattleButton", 
    "_DemonstratorWindow__gameplaySelected", 
    "_DemonstratorWindow__getAvailableBattleLevelRange", 
    "_DemonstratorWindow__getAvailableLevelsBattleTypes", 
    "_DemonstratorWindow__isCommander", 
    "_DemonstratorWindow__isDemonstratorExpert", 
    "_DemonstratorWindow__isInUnit", 
    "_DemonstratorWindow__itemsCache", 
    "_DemonstratorWindow__levelSelected", 
    "_DemonstratorWindow__lobbyContext", 
    "_DemonstratorWindow__mapListDP", 
    "_DemonstratorWindow__mapSelected", 
    "_DemonstratorWindow__onServerSettingChanged", 
    "_DemonstratorWindow__onSettingsChanged", 
    "_DemonstratorWindow__onVehicleChanged", 
    "_DemonstratorWindow__packMMData", 
    "_DemonstratorWindow__removeListeners", 
    "_DemonstratorWindow__setGameplayTabs", 
    "_DemonstratorWindow__setLevelsList", 
    "_DemonstratorWindow__setMapsList", 
    "_DemonstratorWindow__setPlatoonWarning", 
    "_DemonstratorWindow__setSpawnsList", 
    "_DemonstratorWindow__settingsCore", 
    "_DemonstratorWindow__spawnSelected", 
    "_DemonstratorWindow__vehicleSelected", 
    "_dispose", 
    "_populate", 
    "onBattleStart", 
    "onGameplaySelected", 
    "onLvlSelected", 
    "onMapSelected", 
    "onPrbEntitySwitched", 
    "onSpawnSelected", 
    "onUnitPlayerRolesChanged", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.DemonstratorWindowMeta.DemonstratorWindowMeta", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__disableBattleButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__enableBattleButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__getAvailableBattleLevelRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__getAvailableLevelsBattleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__isCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__isInUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__packMMData

- Kind: method
- Signature: (self, arenaTypeID, levelType, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setGameplayTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setLevelsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setMapsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setPlatoonWarning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setSpawnsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onBattleStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onGameplaySelected

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onLvlSelected

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onMapSelected

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onSpawnSelected

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onUnitPlayerRolesChanged

- Kind: method
- Signature: (self, pInfo, pPermissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "as_enableBattleButtonS", 
    "as_enableExtendedSettingsS", 
    "as_enablePlatoonWarningS", 
    "as_getDPS", 
    "as_setGameplayTabsS", 
    "as_setLevelsS", 
    "as_setSpawnsS", 
    "onBattleStart", 
    "onGameplaySelected", 
    "onLvlSelected", 
    "onMapSelected", 
    "onSpawnSelected"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_enableBattleButtonS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_enableExtendedSettingsS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_enablePlatoonWarningS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_getDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_setGameplayTabsS

- Kind: method
- Signature: (self, tabList, selectedTab)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_setLevelsS

- Kind: method
- Signature: (self, lvlList, selectedLvl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_setSpawnsS

- Kind: method
- Signature: (self, spawnList, selectedSpawn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onBattleStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onGameplaySelected

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onLvlSelected

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onMapSelected

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onSpawnSelected

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.GAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.GAMEPLAY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "ASSAULT", 
    "ASSAULT1", 
    "ASSAULT2", 
    "CLAN", 
    "COMP7", 
    "CTF", 
    "CTF_30X30", 
    "DOMINATION", 
    "DOMINATION_30X30", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_TRAINING", 
    "ESCORT", 
    "EVENT", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FORTIFICATION", 
    "HISTORICAL", 
    "NATION", 
    "NEUTRAL", 
    "RANDOM", 
    "RANKED", 
    "RANKED_10X10", 
    "RESOURCE_POINT", 
    "SQUAD", 
    "TEAM", 
    "TEAM_7X7", 
    "TRAINING", 
    "platoon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener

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

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore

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

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "getSelectedIdxHandler", 
    "pyGetSelectedIdx", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "pySortOn", 
    "refreshRandomItems", 
    "refreshSingleItem", 
    "sortOnHandler", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.getSelectedIdxHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.pyRequestItemAt

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.pyRequestItemRange

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.pySortOn

- Kind: method
- Signature: (self, fields, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.refreshRandomItems

- Kind: method
- Signature: (self, indexes, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.refreshSingleItem

- Kind: method
- Signature: (self, index, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.sortOnHandler

- Kind: method
- Signature: (self, fieldName, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.sortedCollection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_MapListDataProvider__lobbyContext", 
    "buildList", 
    "clear", 
    "collection", 
    "dispose", 
    "emptyItem", 
    "rebuildList"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.ListDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.buildList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.rebuildList

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.SPAWNS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ANY", 
    "BLUE", 
    "RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow._logger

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

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.isDemonstratorExpert

- Kind: function
- Signature: (attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.itemgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.DemonstratorWindow.viewitems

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

- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache._ArenasCache__getPointsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache.cache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ArenasCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.BATTLE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_enableBattleButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_enableExtendedSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_enablePlatoonWarningS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_setGameplayTabsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_setLevelsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.as_setSpawnsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onBattleStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onGameplaySelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onLvlSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onMapSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta.onSpawnSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__disableBattleButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__enableBattleButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__getAvailableBattleLevelRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__getAvailableLevelsBattleTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__isCommander (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__isInUnit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__packMMData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setGameplayTabs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setLevelsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setMapsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setPlatoonWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._DemonstratorWindow__setSpawnsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onBattleStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onGameplaySelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onLvlSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onMapSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onSpawnSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onUnitPlayerRolesChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — INHERITS → gui.Scaleform.daapi.view.meta.DemonstratorWindowMeta.DemonstratorWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.DemonstratorWindow — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.GAMEPLAY — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.refreshRandomItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.refreshSingleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.ListDAAPIDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.MapListDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.ListDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.SPAWNS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow.itemgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow — IMPORTS → ArenaType (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow — IMPORTS → account_helpers.gameplay_ctx (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.DemonstratorWindow — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:58Z | runtime_introspection | Read-only REPL inventory: 144 symbols and 148 relationships.
