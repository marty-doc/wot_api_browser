# gui.wgcg.loadouts_assistant.context runtime API

- Module: gui.wgcg.loadouts_assistant.context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:11Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.wgcg.loadouts_assistant.context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CommonWebRequestCtx", 
    "EasyTankEquipCtx", 
    "GenericLoadoutAssistanceCtx", 
    "List", 
    "LoadoutsAssistantCtx", 
    "Set", 
    "SupportedWotldaLoadoutType", 
    "WebRequestDataType"
  ]
}

### gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getOwnClanDbID", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

### gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx._getOwnClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx.getFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.loadouts_assistant.context.EasyTankEquipCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_LOADOUT_TYPES"
  ], 
  "bases": [
    "gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx"
  ]
}

### gui.wgcg.loadouts_assistant.context.GenericLoadoutAssistanceCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "addLoadoutTypes"
  ], 
  "bases": [
    "gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx"
  ]
}

### gui.wgcg.loadouts_assistant.context.GenericLoadoutAssistanceCtx.addLoadoutTypes

- Kind: method
- Signature: (self, types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.loadouts_assistant.context.GenericLoadoutAssistanceCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "types"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/loadouts_assistant/context.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.loadouts_assistant.context.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LOADOUT_TYPES", 
    "getClientCacheUpdatedAt", 
    "getLoadoutTypes", 
    "getLoadoutTypesForRequest", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx.getClientCacheUpdatedAt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/loadouts_assistant/context.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx.getLoadoutTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/loadouts_assistant/context.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx.getLoadoutTypesForRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/loadouts_assistant/context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/loadouts_assistant/context.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/loadouts_assistant/context.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.loadouts_assistant.context.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### gui.wgcg.loadouts_assistant.context.SupportedWotldaLoadoutType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREW", 
    "EASY_TANK_EQUIP", 
    "ONSLAUGHT", 
    "RANDOM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.wgcg.loadouts_assistant.context.WebRequestDataType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 121, 
  "attribute_names": [
    "ACCEPT_APPLICATION", 
    "ACCEPT_INVITE", 
    "ACCOUNT_APPLICATIONS_COUNT", 
    "ACCOUNT_INVITES", 
    "AGATE_GET_INVENTORY_ENTITLEMENTS_V5", 
    "AGATE_INVENTORY_ENTITLEMENTS", 
    "CLANS_INFO", 
    "CLAN_ACCOUNTS", 
    "CLAN_APPLICATIONS", 
    "CLAN_FAVOURITE_ATTRS", 
    "CLAN_GLOBAL_MAP_STATS", 
    "CLAN_GM_FRONTS", 
    "CLAN_INFO", 
    "CLAN_INVITATIONS_COUNT", 
    "CLAN_INVITES", 
    "CLAN_MEMBERS", 
    "CLAN_MEMBERS_RATING", 
    "CLAN_PROVINCES", 
    "CLAN_RATINGS", 
    "CLAN_SUPPLY_CLAIM_QUESTS_REWARDS", 
    "CLAN_SUPPLY_GET_PROGRESSION_PROGRESS", 
    "CLAN_SUPPLY_GET_PROGRESSION_SETTINGS", 
    "CLAN_SUPPLY_GET_QUESTS", 
    "CLAN_SUPPLY_GET_SETTINGS", 
    "CLAN_SUPPLY_POST_QUESTS", 
    "CLAN_SUPPLY_PURCHASE_PROGRESSION_STAGE", 
    "CRAFTMACHINE_MODULES_INFO", 
    "CREATE_APPLICATIONS", 
    "CREATE_INVITES", 
    "DECLINE_APPLICATION", 
    "DECLINE_INVITE", 
    "DECLINE_INVITES", 
    "DELETE_BEST_FRIEND", 
    "EVENT_BOARDS_GET_EVENTS_DATA", 
    "EVENT_BOARDS_GET_HANGAR_FLAG", 
    "EVENT_BOARDS_GET_LEADERBOARD", 
    "EVENT_BOARDS_GET_MY_EVENT_TOP", 
    "EVENT_BOARDS_GET_MY_LEADERBOARD_POSITION", 
    "EVENT_BOARDS_GET_PLAYER_DATA", 
    "EVENT_BOARDS_GET_PLAYER_PROGRESSION", 
    "EVENT_BOARDS_JOIN_EVENT", 
    "EVENT_BOARDS_LEAVE_EVENT", 
    "FRIEND_LIST", 
    "FRIEND_STATE", 
    "GET_ACCOUNT_APPLICATIONS", 
    "GET_RECOMMENDED_CLANS", 
    "GIFT_SYSTEM_POST_GIFT", 
    "GIFT_SYSTEM_STATE", 
    "HOF_USER_EXCLUDE", 
    "HOF_USER_INFO", 
    "HOF_USER_RESTORE", 
    "INGAME_TOURNAMENT_GET_DATA", 
    "LOGIN", 
    "LOGOUT", 
    "MAPBOX_PROGRESSION", 
    "MAPBOX_SURVEY_COMPLETE", 
    "MAPBOX_SURVEY_URL", 
    "PING", 
    "PLATFORM_FETCH_PRODUCT_LIST", 
    "PLATFORM_GET_USER_SUBSCRIPTIONS", 
    "POST_GATHER_FRIEND_NY_RESOURCES", 
    "PROMO_GET_TEASER", 
    "PROMO_GET_UNREAD", 
    "PROMO_SEND_LOG", 
    "PROMO_TEASER_SHOWN", 
    "PUT_BEST_FRIEND", 
    "RANKED_LEAGUE_POSITION", 
    "RANKED_YEAR_POSITION", 
    "SEARCH_CLANS", 
    "SPA_GET_ACCOUNT_ATTRIBUTE", 
    "STRONGHOLD_ASSIGN", 
    "STRONGHOLD_BATTLE_QUEUE", 
    "STRONGHOLD_CHANGE_OPENED", 
    "STRONGHOLD_EVENT_CLAN_INFO", 
    "STRONGHOLD_EVENT_GET_FROZEN_VEHICLES", 
    "STRONGHOLD_EVENT_SETTINGS", 
    "STRONGHOLD_EVENT_UNFREEZE_VEHICLE", 
    "STRONGHOLD_GIVE_LEADERSHIP", 
    "STRONGHOLD_INFO", 
    "STRONGHOLD_JOIN_BATTLE", 
    "STRONGHOLD_KICK", 
    "STRONGHOLD_LEAVE", 
    "STRONGHOLD_LEAVE_MODE", 
    "STRONGHOLD_MATCHMAKING_INFO", 
    "STRONGHOLD_SEND_INVITE", 
    "STRONGHOLD_SET_EQUIPMENT_COMMANDER", 
    "STRONGHOLD_SET_PLAYER_STATE", 
    "STRONGHOLD_SET_RESERVE", 
    "STRONGHOLD_SET_SLOT_VEHICLES_FILTER", 
    "STRONGHOLD_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "STRONGHOLD_SET_VEHICLE", 
    "STRONGHOLD_SLOT_VEHICLE_FILTERS_UPDATE", 
    "STRONGHOLD_STATISTICS", 
    "STRONGHOLD_STOP_PLAYERS_MATCHING", 
    "STRONGHOLD_TAKE_LEADERSHIP", 
    "STRONGHOLD_UNASSIGN", 
    "STRONGHOLD_UNSET_RESERVE", 
    "STRONGHOLD_UPDATE", 
    "TOURNAMENT_ASSIGN", 
    "TOURNAMENT_BATTLE_QUEUE", 
    "TOURNAMENT_CHANGE_OPENED", 
    "TOURNAMENT_GIVE_LEADERSHIP", 
    "TOURNAMENT_JOIN_BATTLE", 
    "TOURNAMENT_KICK", 
    "TOURNAMENT_LEAVE", 
    "TOURNAMENT_LEAVE_MODE", 
    "TOURNAMENT_MATCHMAKING_INFO", 
    "TOURNAMENT_SEND_INVITE", 
    "TOURNAMENT_SET_PLAYER_STATE", 
    "TOURNAMENT_SET_SLOT_VEHICLES_FILTER", 
    "TOURNAMENT_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "TOURNAMENT_SET_VEHICLE", 
    "TOURNAMENT_SLOT_VEHICLE_FILTERS_UPDATE", 
    "TOURNAMENT_STOP_PLAYERS_MATCHING", 
    "TOURNAMENT_TAKE_LEADERSHIP", 
    "TOURNAMENT_UPDATE", 
    "UI_LOGGING_SESSION", 
    "W2GT_DATA", 
    "WOTLDA_GET_LOADOUTS", 
    "WOT_SHOP_BUY_STOREFRONT_PRODUCT", 
    "WOT_SHOP_GET_STOREFRONT_PRODUCTS"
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

- gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx._getOwnClanDbID (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx.getFields (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx.isCaching (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.context.CommonWebRequestCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.wgcg.loadouts_assistant.context.EasyTankEquipCtx — INHERITS → gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx (Runtime class __bases__)
- gui.wgcg.loadouts_assistant.context.GenericLoadoutAssistanceCtx — DECLARES_METHOD → gui.wgcg.loadouts_assistant.context.GenericLoadoutAssistanceCtx.addLoadoutTypes (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.context.GenericLoadoutAssistanceCtx — INHERITS → gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx (Runtime class __bases__)
- gui.wgcg.loadouts_assistant.context.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.wgcg.loadouts_assistant.context.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx — DECLARES_METHOD → gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx.getClientCacheUpdatedAt (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx — DECLARES_METHOD → gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx.getLoadoutTypes (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx — DECLARES_METHOD → gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx.getLoadoutTypesForRequest (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx — DECLARES_METHOD → gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx — DECLARES_METHOD → gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.loadouts_assistant.context.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- gui.wgcg.loadouts_assistant.context.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- gui.wgcg.loadouts_assistant.context.SupportedWotldaLoadoutType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.wgcg.loadouts_assistant.context.WebRequestDataType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:11Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 24 relationships.
