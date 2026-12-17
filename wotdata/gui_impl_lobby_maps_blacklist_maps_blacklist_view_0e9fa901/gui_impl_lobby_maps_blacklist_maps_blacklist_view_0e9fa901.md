# gui.impl.lobby.maps_blacklist.maps_blacklist_view runtime API

- Module: gui.impl.lobby.maps_blacklist.maps_blacklist_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:04Z
- Symbols: 343
- Resources: 0

## Runtime symbols

### gui.impl.lobby.maps_blacklist.maps_blacklist_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "AcyclicNotifier", 
    "ArenaType", 
    "CAMOUFLAGE_KINDS", 
    "ExcludedMapsTooltip", 
    "ExcludedMapsTooltipModel", 
    "HANGAR_FILTERED_SOUND_SPACE", 
    "IGameSessionController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "MENU", 
    "MapStateEnum", 
    "MapsBlackListChanger", 
    "MapsBlackListRemover", 
    "MapsBlackListSetter", 
    "MapsBlacklistDialog", 
    "MapsBlacklistMapFilterModel", 
    "MapsBlacklistSlotModel", 
    "MapsBlacklistView", 
    "MapsBlacklistViewModel", 
    "Notifiable", 
    "PREMIUM_TYPE", 
    "PremiumConfigs", 
    "R", 
    "RS_TIER", 
    "SlotTypeEnum", 
    "SoftException", 
    "SystemMessages", 
    "View", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "Waiting", 
    "_logger", 
    "args2params", 
    "buildSlotsMap", 
    "buildSlotsModels", 
    "decorators", 
    "dependency", 
    "dialogs", 
    "g_playerEvents", 
    "getBuyPremiumUrl", 
    "getExcludedMapsPromoData", 
    "getWotPlusShopUrl", 
    "i18n", 
    "logging", 
    "renewableSubscriptionsConfigSchema", 
    "showShop", 
    "time_formatters", 
    "time_utils", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.AcyclicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_onNotification"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.SimpleNotifier"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.AcyclicNotifier._onNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.AcyclicNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltip"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getMapCount", 
    "getMaxCooldownTimeStr", 
    "setMapCount", 
    "setMaxCooldownTimeStr"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/excluded_maps/excluded_maps_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel.getMapCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/excluded_maps/excluded_maps_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel.getMaxCooldownTimeStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/excluded_maps/excluded_maps_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel.setMapCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/excluded_maps/excluded_maps_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel.setMaxCooldownTimeStr

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/excluded_maps/excluded_maps_tooltip_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.HANGAR_FILTERED_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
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

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2533, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/MENU.py", 
    "first_line": 3439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "MAPS_BLACKLIST_SLOT_STATE_ACTIVE", 
    "MAPS_BLACKLIST_SLOT_STATE_ACTIVE_NO_HOVER", 
    "MAPS_BLACKLIST_SLOT_STATE_CHANGE", 
    "MAPS_BLACKLIST_SLOT_STATE_COOLDOWN", 
    "MAPS_BLACKLIST_SLOT_STATE_DISABLED", 
    "MAPS_BLACKLIST_SLOT_STATE_SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlackListChanger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.common._MapsBlackListSelector"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlackListRemover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.common._MapsBlackListSelector"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlackListSetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.common._MapsBlackListSelector"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillOptions", 
    "_getAdditionalData", 
    "_getEvents", 
    "_onLoading", 
    "_onSelectionChanged", 
    "_setContentMessage", 
    "_setTitle"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._fillOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_confirm_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_confirm_view.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_confirm_view.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_confirm_view.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._onSelectionChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_confirm_view.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._setContentMessage

- Kind: method
- Signature: (self, mapAmount, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mapAmount", 
      "mapName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_confirm_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._setTitle

- Kind: method
- Signature: (self, mapAmount, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mapAmount", 
      "mapName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_confirm_view.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getFilterID", 
    "getFilterName", 
    "getSelected", 
    "setFilterID", 
    "setFilterName", 
    "setSelected"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_map_filter_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.getFilterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_map_filter_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.getFilterName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_map_filter_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.getSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_map_filter_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.setFilterID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_map_filter_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.setFilterName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_map_filter_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.setSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_map_filter_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getCooldownTime", 
    "getFiltered", 
    "getMapId", 
    "getSeasonId", 
    "getSlotType", 
    "getState", 
    "setCooldownTime", 
    "setFiltered", 
    "setMapId", 
    "setSeasonId", 
    "setSlotType", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_slot_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_slot_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getFiltered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_slot_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getMapId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_slot_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_slot_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getSlotType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_slot_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_slot_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setCooldownTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_slot_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setFiltered

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_slot_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setMapId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_slot_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setSeasonId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_slot_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setSlotType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_slot_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_slot_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MapsBlacklistView__applyFilter", 
    "_MapsBlacklistView__gameSession", 
    "_MapsBlacklistView__getDisabledMap", 
    "_MapsBlacklistView__hasFreeOrExpiredSlots", 
    "_MapsBlacklistView__initFilterData", 
    "_MapsBlacklistView__lobbyContext", 
    "_MapsBlacklistView__mapNameToID", 
    "_MapsBlacklistView__onDestroy", 
    "_MapsBlacklistView__onFilterReset", 
    "_MapsBlacklistView__onFilterSelected", 
    "_MapsBlacklistView__onMapAddToBlacklist", 
    "_MapsBlacklistView__onMapRemoveFromBlacklist", 
    "_MapsBlacklistView__onServerSettingsChanged", 
    "_MapsBlacklistView__onShopOpenPremium", 
    "_MapsBlacklistView__onShopOpenWotPlus", 
    "_MapsBlacklistView__onWindowClose", 
    "_MapsBlacklistView__onWotPlusChanged", 
    "_MapsBlacklistView__sendMapChangingRequest", 
    "_MapsBlacklistView__sendMapRemovingRequest", 
    "_MapsBlacklistView__showMapConfirmDialog", 
    "_MapsBlacklistView__update", 
    "_MapsBlacklistView__updateAvailableMaps", 
    "_MapsBlacklistView__updateDisabledMaps", 
    "_MapsBlacklistView__updateMainData", 
    "_MapsBlacklistView__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_initialize", 
    "_onConfigModelUpdated", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__applyFilter

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__getDisabledMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__hasFreeOrExpiredSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__initFilterData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__mapNameToID

- Kind: method
- Signature: (mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mapName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onDestroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onFilterReset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onFilterSelected

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onMapAddToBlacklist

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onMapRemoveFromBlacklist

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onShopOpenPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onShopOpenWotPlus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onWotPlusChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__sendMapChangingRequest

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__sendMapRemovingRequest

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__showMapConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__updateAvailableMaps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__updateDisabledMaps

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__updateMainData

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._initialize

- Kind: method
- Signature: (self, exitEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exitEvent"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/maps_blacklist/maps_blacklist_view.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "disabledMaps", 
    "getCooldownTime", 
    "getDisabledMapsType", 
    "getIsFilterApplied", 
    "getMapsFiltersType", 
    "getMapsSelected", 
    "getMapsTotal", 
    "getMapsType", 
    "maps", 
    "mapsFilters", 
    "onBackAction", 
    "onCloseEvent", 
    "onFilterClick", 
    "onFilterReset", 
    "onInitialized", 
    "onMapAddToBlacklistEvent", 
    "onMapRemoveFromBlacklistEvent", 
    "onShopOpenPremium", 
    "onShopOpenWotPlus", 
    "setCooldownTime", 
    "setIsFilterApplied", 
    "setMapsSelected", 
    "setMapsTotal"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_view_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.disabledMaps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getDisabledMapsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getIsFilterApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_view_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getMapsFiltersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getMapsSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getMapsTotal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_view_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getMapsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.maps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.mapsFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.setCooldownTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_view_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.setIsFilterApplied

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_view_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.setMapsSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_view_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.setMapsTotal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/premacc/maps_blacklist_view_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE.activePremium

- Kind: method
- Signature: (cls, premMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "premMask"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE.initialData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.PremiumConfigs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.RS_TIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.SlotTypeEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NONE", 
    "PREMIUM", 
    "WOTPLUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__args", 
    "_View__eventManager", 
    "_View__isFocused", 
    "_View__isShown", 
    "_View__kwargs", 
    "_View__showingStatus", 
    "_View__soundExtension", 
    "_View__viewModel", 
    "_View__viewStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cOnViewEventReceived", 
    "_cReady", 
    "_cShowingStatusChanged", 
    "_cViewStatusChanged", 
    "_finalize", 
    "_initialize", 
    "_onFocus", 
    "_onHidden", 
    "_onLoaded", 
    "_onLoading", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "_swapStates", 
    "addChild", 
    "canBeClosed", 
    "checkViewFlags", 
    "createContextMenu", 
    "createPopOver", 
    "createToolTip", 
    "destroy", 
    "destroyWindow", 
    "getChild", 
    "getChildView", 
    "getParentView", 
    "getParentWindow", 
    "getViewModel", 
    "getWindow", 
    "hide", 
    "isFocused", 
    "layer", 
    "layoutID", 
    "load", 
    "onFocusChanged", 
    "onShowingStatusChanged", 
    "onStatusChanged", 
    "removeChild", 
    "setChildView", 
    "sharedLayoutID", 
    "show", 
    "showingStatus", 
    "soundManager", 
    "uniqueID", 
    "viewFlags", 
    "viewStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cOnViewEventReceived

- Kind: method
- Signature: (self, cppObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cppObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cViewStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "focused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._swapStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldStatus", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.addChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "childId", 
      "view", 
      "loadImmediately"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.checkViewFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.destroyWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getChild

- Kind: method
- Signature: (self, childId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "childId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getChildView

- Kind: method
- Signature: (self, resourceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getParentView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.removeChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "childId", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.setChildView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resourceID", 
      "view", 
      "chFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.viewFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.viewStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.View"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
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

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view._logger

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

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.buildSlotsMap

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.buildSlotsModels

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.getBuyPremiumUrl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/shop_helpers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.getExcludedMapsPromoData

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.getWotPlusShopUrl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/store/browser/shop_helpers.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.renewableSubscriptionsConfigSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.showShop

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.maps_blacklist.maps_blacklist_view.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.maps_blacklist.maps_blacklist_view.AcyclicNotifier — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.AcyclicNotifier._onNotification (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.AcyclicNotifier — INHERITS → gui.shared.utils.scheduled_notifications.SimpleNotifier (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel.getMapCount (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel.getMaxCooldownTimeStr (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel.setMapCount (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel.setMaxCooldownTimeStr (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltip — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ExcludedMapsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.browser_customtitle (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.classesShort (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.contextmenu (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_months (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_months_full (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_months_short (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.denunciation (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.header_level (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.header_vehicletype (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.internetProviderName (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.internetProviderTariff (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.levels (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.levels_roman (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.loading_battletypes (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.nations (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.tank_params (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU.tankmen (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlackListChanger — INHERITS → gui.shared.gui_items.processors.common._MapsBlackListSelector (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlackListRemover — INHERITS → gui.shared.gui_items.processors.common._MapsBlackListSelector (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlackListSetter — INHERITS → gui.shared.gui_items.processors.common._MapsBlackListSelector (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._fillOptions (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._getEvents (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._onSelectionChanged (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._setContentMessage (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog._setTitle (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistDialog — INHERITS → gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.getFilterID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.getFilterName (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.getSelected (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.setFilterID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.setFilterName (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel.setSelected (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistMapFilterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getCooldownTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getFiltered (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getMapId (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getSeasonId (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getSlotType (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.getState (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setCooldownTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setFiltered (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setMapId (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setSeasonId (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setSlotType (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel.setState (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistSlotModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getCooldownTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getDisabledMapsType (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getIsFilterApplied (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getMapsFiltersType (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getMapsSelected (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getMapsTotal (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.getMapsType (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.setCooldownTime (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.setIsFilterApplied (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.setMapsSelected (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.setMapsTotal (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.disabledMaps (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.maps (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel.mapsFilters (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__applyFilter (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__getDisabledMap (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__hasFreeOrExpiredSlots (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__initFilterData (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__mapNameToID (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onDestroy (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onFilterReset (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onFilterSelected (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onMapAddToBlacklist (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onMapRemoveFromBlacklist (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onShopOpenPremium (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onShopOpenWotPlus (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onWindowClose (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__onWotPlusChanged (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__sendMapChangingRequest (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__sendMapRemovingRequest (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__showMapConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__update (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__updateAvailableMaps (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__updateDisabledMaps (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._MapsBlacklistView__updateMainData (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._getEvents (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.MapsBlacklistView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.addNotificator (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.addNotificators (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.clearNotification (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.startNotification (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable.stopNotification (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.PremiumConfigs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.SlotTypeEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cFini (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cFocusChanged (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cInit (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cOnViewEventReceived (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cReady (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._cViewStatusChanged (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onFocus (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onHidden (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onLoaded (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onReady (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._onShown (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View._swapStates (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.addChild (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.canBeClosed (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.checkViewFlags (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.createPopOver (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.createToolTip (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.destroy (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.destroyWindow (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getChild (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getChildView (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getParentView (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getViewModel (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.getWindow (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.hide (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.load (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.removeChild (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.setChildView (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.show (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.isFocused (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.layer (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.layoutID (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.showingStatus (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.soundManager (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.uniqueID (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.viewFlags (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — DECLARES_PROPERTY → gui.impl.lobby.maps_blacklist.maps_blacklist_view.View.viewStatus (Runtime property descriptor)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.View — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — DECLARES_METHOD → gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view — EXPOSES_RUNTIME_INSTANCE → renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view — IMPORTS → ArenaType (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view — IMPORTS → gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view — IMPORTS → gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist.maps_blacklist_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:04Z | runtime_introspection | Read-only REPL inventory: 343 symbols and 344 relationships.
