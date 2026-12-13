# gui.shared.gui_items.processors runtime API

- Module: gui.shared.gui_items.processors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:14Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.processors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "AccountCommands", 
    "BigWorld", 
    "GroupedRequestProcessor", 
    "GroupedServerResponse", 
    "IItemsCache", 
    "ItemProcessor", 
    "Processor", 
    "ResultMsg", 
    "SM_TYPE", 
    "SYSTEM_MESSAGES", 
    "VehicleItemProcessor", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "battle_pass", 
    "blueprints_convert_sale", 
    "challenges", 
    "code2str", 
    "common", 
    "dependency", 
    "functools", 
    "goodies", 
    "i18n", 
    "logging", 
    "loot_boxes", 
    "makeError", 
    "makeI18nError", 
    "makeI18nSuccess", 
    "makeSuccess", 
    "messages", 
    "module", 
    "namedtuple", 
    "offers", 
    "player_satisfaction_rating", 
    "plugins", 
    "proc_plugs", 
    "quests", 
    "session_stats", 
    "tankman", 
    "typing", 
    "veh_post_progression", 
    "vehicle", 
    "zip"
  ]
}

### gui.shared.gui_items.processors.GroupedRequestProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_lockedVehicleHandler", 
    "_makeErrorData", 
    "_makeSuccessData", 
    "_request", 
    "_response"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.GroupedRequestProcessor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.GroupedRequestProcessor"
}

### gui.shared.gui_items.processors.GroupedRequestProcessor._makeErrorData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.GroupedRequestProcessor"
}

### gui.shared.gui_items.processors.GroupedRequestProcessor._makeSuccessData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.GroupedRequestProcessor"
}

### gui.shared.gui_items.processors.GroupedRequestProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.GroupedRequestProcessor"
}

### gui.shared.gui_items.processors.GroupedRequestProcessor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.GroupedRequestProcessor"
}

### gui.shared.gui_items.processors.GroupedServerResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.GroupedServerResponse"
  ]
}

### gui.shared.gui_items.processors.IItemsCache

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

### gui.shared.gui_items.processors.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.IItemsCache"
}

### gui.shared.gui_items.processors.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.IItemsCache"
}

### gui.shared.gui_items.processors.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.IItemsCache"
}

### gui.shared.gui_items.processors.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.IItemsCache"
}

### gui.shared.gui_items.processors.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.IItemsCache"
}

### gui.shared.gui_items.processors.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.IItemsCache"
}

### gui.shared.gui_items.processors.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.IItemsCache"
}

### gui.shared.gui_items.processors.ItemProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_response"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.ItemProcessor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.ItemProcessor"
}

### gui.shared.gui_items.processors.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

### gui.shared.gui_items.processors.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

### gui.shared.gui_items.processors.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

### gui.shared.gui_items.processors.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

### gui.shared.gui_items.processors.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

### gui.shared.gui_items.processors.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

### gui.shared.gui_items.processors.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

### gui.shared.gui_items.processors.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

### gui.shared.gui_items.processors.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

### gui.shared.gui_items.processors.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

### gui.shared.gui_items.processors.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

### gui.shared.gui_items.processors.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.Processor"
}

### gui.shared.gui_items.processors.ResultMsg

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ResultMsg(success, userMsg, sysMsgType, msgPriority, msgData, auxData)

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "auxData", 
    "msgData", 
    "msgPriority", 
    "success", 
    "sysMsgType", 
    "userMsg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.gui_items.processors.ResultMsg._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

### gui.shared.gui_items.processors.ResultMsg._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ResultMsg object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

### gui.shared.gui_items.processors.ResultMsg._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ResultMsg object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

### gui.shared.gui_items.processors.ResultMsg.auxData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

### gui.shared.gui_items.processors.ResultMsg.msgData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

### gui.shared.gui_items.processors.ResultMsg.msgPriority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

### gui.shared.gui_items.processors.ResultMsg.success

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

### gui.shared.gui_items.processors.ResultMsg.sysMsgType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

### gui.shared.gui_items.processors.ResultMsg.userMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.processors.ResultMsg"
}

### gui.shared.gui_items.processors.SYSTEM_MESSAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Kind: method
- Signature: (cls, extra, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.getWalletStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.prebattle_request_name

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.unit_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.unit_notification

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.unit_notification_divisiontype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.unit_warnings

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

### gui.shared.gui_items.processors.SYSTEM_MESSAGES.unitbrowser_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.SYSTEM_MESSAGES"
}

### gui.shared.gui_items.processors.VehicleItemProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

### gui.shared.gui_items.processors._logger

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

### gui.shared.gui_items.processors.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.code2str

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.makeI18nError

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.makeI18nSuccess

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.makeSuccess

- Kind: function
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.processors.GroupedRequestProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.GroupedRequestProcessor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.GroupedRequestProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.GroupedRequestProcessor._makeErrorData (Runtime class dictionary)
- gui.shared.gui_items.processors.GroupedRequestProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.GroupedRequestProcessor._makeSuccessData (Runtime class dictionary)
- gui.shared.gui_items.processors.GroupedRequestProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.GroupedRequestProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.GroupedRequestProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.GroupedRequestProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.GroupedRequestProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.GroupedServerResponse — INHERITS → gui.shared.gui_items.processors.GroupedServerResponse (Runtime class __bases__)
- gui.shared.gui_items.processors.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.processors.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.processors.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.processors.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.processors.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.processors.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.processors.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.processors.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.processors.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.processors.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.processors.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.processors.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.processors.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.processors.ItemProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.ItemProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.ItemProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.ResultMsg — DECLARES_METHOD → gui.shared.gui_items.processors.ResultMsg._asdict (Runtime class dictionary)
- gui.shared.gui_items.processors.ResultMsg — DECLARES_METHOD → gui.shared.gui_items.processors.ResultMsg._make (Runtime class dictionary)
- gui.shared.gui_items.processors.ResultMsg — DECLARES_METHOD → gui.shared.gui_items.processors.ResultMsg._replace (Runtime class dictionary)
- gui.shared.gui_items.processors.ResultMsg — DECLARES_PROPERTY → gui.shared.gui_items.processors.ResultMsg.auxData (Runtime property descriptor)
- gui.shared.gui_items.processors.ResultMsg — DECLARES_PROPERTY → gui.shared.gui_items.processors.ResultMsg.msgData (Runtime property descriptor)
- gui.shared.gui_items.processors.ResultMsg — DECLARES_PROPERTY → gui.shared.gui_items.processors.ResultMsg.msgPriority (Runtime property descriptor)
- gui.shared.gui_items.processors.ResultMsg — DECLARES_PROPERTY → gui.shared.gui_items.processors.ResultMsg.success (Runtime property descriptor)
- gui.shared.gui_items.processors.ResultMsg — DECLARES_PROPERTY → gui.shared.gui_items.processors.ResultMsg.sysMsgType (Runtime property descriptor)
- gui.shared.gui_items.processors.ResultMsg — DECLARES_PROPERTY → gui.shared.gui_items.processors.ResultMsg.userMsg (Runtime property descriptor)
- gui.shared.gui_items.processors.ResultMsg — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.processors.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.processors.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.processors.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.processors.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.processors.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.processors.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.processors.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.processors.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES — DECLARES_METHOD → gui.shared.gui_items.processors.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.shared.gui_items.processors.SYSTEM_MESSAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.VehicleItemProcessor — INHERITS → gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors — IMPORTS → AccountCommands (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → functools (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → gui.shared.gui_items.processors.battle_pass (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → gui.shared.gui_items.processors.blueprints_convert_sale (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → gui.shared.gui_items.processors.challenges (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → gui.shared.gui_items.processors.common (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → gui.shared.gui_items.processors.goodies (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → gui.shared.gui_items.processors.loot_boxes (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → gui.shared.gui_items.processors.messages (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → gui.shared.gui_items.processors.module (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → gui.shared.gui_items.processors.offers (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → gui.shared.gui_items.processors.player_satisfaction_rating (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → gui.shared.gui_items.processors.quests (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → gui.shared.gui_items.processors.session_stats (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → gui.shared.gui_items.processors.tankman (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → gui.shared.gui_items.processors.veh_post_progression (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → gui.shared.gui_items.processors.vehicle (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.gui_items.processors — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:14Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 77 relationships.
