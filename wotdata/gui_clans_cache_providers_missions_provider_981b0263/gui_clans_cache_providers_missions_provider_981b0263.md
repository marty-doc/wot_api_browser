# gui.clans.cache_providers.missions_provider runtime API

- Module: gui.clans.cache_providers.missions_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:44:38Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### gui.clans.cache_providers.missions_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "ClientMissionsProvider", 
    "DialogsInterface", 
    "EVENT_BUS_SCOPE", 
    "IBaseProvider", 
    "IGlobalListener", 
    "ILobbyContext", 
    "QUESTS_ALIASES", 
    "ServicesLocator", 
    "TIME_TO_UPDATE_HANGAR_FLAG", 
    "adisp_process", 
    "dependency", 
    "events", 
    "g_eventBus"
  ]
}

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ClientMissionsProvider__onMissionsActivate", 
    "_ClientMissionsProvider__onMissionsDeactivate", 
    "_ClientMissionsProvider__onMissionsTabChanged", 
    "_ClientMissionsProvider__onServerSettingChanged", 
    "_ClientMissionsProvider__requestEventboardsData", 
    "_ClientMissionsProvider__showElenPopupDlg", 
    "_ClientMissionsProvider__startEventboardsTimer", 
    "_ClientMissionsProvider__stopEventboardsTimer", 
    "_ClientMissionsProvider__updateEventboardsFlagTimer", 
    "_ClientMissionsProvider__updateEventboardsTimer", 
    "lobbyContext", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.clans.cache_providers.base_provider.IBaseProvider", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__onMissionsActivate

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__onMissionsDeactivate

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__onMissionsTabChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__requestEventboardsData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__showElenPopupDlg

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__startEventboardsTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__stopEventboardsTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__updateEventboardsFlagTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__updateEventboardsTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

### gui.clans.cache_providers.missions_provider.ClientMissionsProvider.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ClientMissionsProvider"
}

### gui.clans.cache_providers.missions_provider.EVENT_BUS_SCOPE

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

### gui.clans.cache_providers.missions_provider.IBaseProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.cache_providers.missions_provider.IBaseProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.IBaseProvider"
}

### gui.clans.cache_providers.missions_provider.IBaseProvider.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.IBaseProvider"
}

### gui.clans.cache_providers.missions_provider.IGlobalListener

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

### gui.clans.cache_providers.missions_provider.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.IGlobalListener"
}

### gui.clans.cache_providers.missions_provider.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.IGlobalListener"
}

### gui.clans.cache_providers.missions_provider.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.IGlobalListener"
}

### gui.clans.cache_providers.missions_provider.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.IGlobalListener"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext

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

### gui.clans.cache_providers.missions_provider.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ILobbyContext"
}

### gui.clans.cache_providers.missions_provider.QUESTS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_MATTERS_VIEW_LINKAGE", 
    "BATTLE_MATTERS_VIEW_PY_ALIAS", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_LINKAGE", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_PY_ALIAS", 
    "EMPTY", 
    "FALLOUT_TILE_CHAINS_VIEW_ALIAS", 
    "FIRST_RUN", 
    "FREE_SLOTS_AND_FREE_QUESTS", 
    "LIVE_OPS_WEB_EVENTS_VIEW_LINKAGE", 
    "LIVE_OPS_WEB_EVENTS_VIEW_PY_ALIAS", 
    "MAPBOX_VIEW_LINKAGE", 
    "MAPBOX_VIEW_PY_ALIAS", 
    "MISSIONS_CATEGORIES_VIEW_LINKAGE", 
    "MISSIONS_CATEGORIES_VIEW_PY_ALIAS", 
    "MISSIONS_EVENT_BOARDS_BODY_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_CARD_RENDERER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_HEADER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_PY_ALIAS", 
    "MISSIONS_FILTER_POPOVER_ALIAS", 
    "MISSIONS_GOLD_HEADER_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_PY_ALIAS", 
    "MISSIONS_MARATHON_VIEW_LINKAGE", 
    "MISSIONS_MARATHON_VIEW_PY_ALIAS", 
    "MISSIONS_PREMIUM_BODY_LINKAGE", 
    "MISSIONS_PREMIUM_HEADER_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_PY_ALIAS", 
    "MISSIONS_TOKEN_POPOVER_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_LINKAGE", 
    "MISSIONS_VIEW_PY_ALIASES", 
    "MISSION_CARD_RENDERER_LINKAGE", 
    "MISSION_PACK_CATEGORY_HEADER_LINKAGE", 
    "MISSION_PACK_CURRENT_VEHICLE_HEADER_LINKAGE", 
    "MISSION_PACK_MARATHON_BODY_LINKAGE", 
    "MISSION_PACK_MARATHON_HEADER_LINKAGE", 
    "NEED_RECEIVED_AWARD", 
    "RENDERER_TYPE_BLOCK_TITLE", 
    "RENDERER_TYPE_QUEST", 
    "SEASON_VIEW_TAB_FALLOUT", 
    "SEASON_VIEW_TAB_RANDOM", 
    "SLOTS_COUNT", 
    "VEHICLE_SELECTOR_CAROUSEL_ALIAS", 
    "VEHICLE_SELECTOR_CAROUSEL_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.cache_providers.missions_provider.ServicesLocator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "appLoader", 
    "battleResults", 
    "boosterStateProvider", 
    "clear", 
    "connectionMgr", 
    "eventsCache", 
    "eventsController", 
    "gameState", 
    "gameplay", 
    "goodiesCache", 
    "hangarSpace", 
    "itemsCache", 
    "lobbyContext", 
    "loginManager", 
    "offersProvider", 
    "onDisconnected", 
    "rareAchievesCache", 
    "settingsCache", 
    "settingsCore", 
    "soundCtrl", 
    "statsCollector", 
    "uiLoggingCore", 
    "webCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.cache_providers.missions_provider.ServicesLocator.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ServicesLocator"
}

### gui.clans.cache_providers.missions_provider.ServicesLocator.onDisconnected

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.cache_providers.missions_provider.ServicesLocator"
}

### gui.clans.cache_providers.missions_provider.TIME_TO_UPDATE_HANGAR_FLAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.clans.cache_providers.missions_provider.adisp_process

- Kind: function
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

- gui.clans.cache_providers.missions_provider.ClientMissionsProvider — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__onMissionsActivate (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__onMissionsDeactivate (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__onMissionsTabChanged (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__onServerSettingChanged (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__requestEventboardsData (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__showElenPopupDlg (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__startEventboardsTimer (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__stopEventboardsTimer (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__updateEventboardsFlagTimer (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ClientMissionsProvider._ClientMissionsProvider__updateEventboardsTimer (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ClientMissionsProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ClientMissionsProvider.stop (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider — INHERITS → gui.clans.cache_providers.base_provider.IBaseProvider (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.ClientMissionsProvider — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.IBaseProvider — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.IBaseProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.IBaseProvider — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.IBaseProvider.stop (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.IBaseProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.IGlobalListener — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.IGlobalListener — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.IGlobalListener — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.IGlobalListener — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.clear (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.update (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_PROPERTY → gui.clans.cache_providers.missions_provider.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.clans.cache_providers.missions_provider.ILobbyContext — DECLARES_PROPERTY → gui.clans.cache_providers.missions_provider.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.clans.cache_providers.missions_provider.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.QUESTS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider.ServicesLocator — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ServicesLocator.clear (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ServicesLocator — DECLARES_METHOD → gui.clans.cache_providers.missions_provider.ServicesLocator.onDisconnected (Runtime class dictionary)
- gui.clans.cache_providers.missions_provider.ServicesLocator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.missions_provider — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.clans.cache_providers.missions_provider — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.clans.cache_providers.missions_provider — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.clans.cache_providers.missions_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:38Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 69 relationships.
