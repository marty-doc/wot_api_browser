# client_request_lib.data_sources.gateway runtime API

- Module: client_request_lib.data_sources.gateway
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:34Z
- Symbols: 126
- Resources: 0

## Runtime symbols

### client_request_lib.data_sources.gateway

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "DEFAULT_SINCE_DELAY", 
    "ERROR_MAP", 
    "EXAMPLES", 
    "GatewayDataAccessor", 
    "LOG_ERROR", 
    "SUCCESS_STATUSES", 
    "absolute_import", 
    "base", 
    "base64compat", 
    "datetime", 
    "dt_time", 
    "exceptions", 
    "from_iso", 
    "get_error_from_response", 
    "json", 
    "parse", 
    "timedelta", 
    "timestamp_to_datetime", 
    "viewitems", 
    "zlib"
  ]
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 120, 
  "attribute_names": [
    "_GatewayDataAccessor__prepare_jwt_header", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_apply_converters", 
    "_get_formatted_language_code", 
    "_preprocess_callback", 
    "_request_data", 
    "accept_application", 
    "accept_invite", 
    "account_statistics", 
    "agate_v4_fetch_product_list_state", 
    "agate_v6_get_user_subscriptions3", 
    "assign_player", 
    "bulk_decline_invites", 
    "buy_storefront_product", 
    "claim_quest_rewards", 
    "clan_statistics", 
    "client_promo_log", 
    "complete_survey", 
    "craftmachine_modules_info", 
    "create_applications", 
    "create_invites", 
    "decline_application", 
    "decline_invite", 
    "delete_best_friend", 
    "get_account_applications", 
    "get_account_applications_count_since", 
    "get_account_attribute_by_prefix", 
    "get_account_invites", 
    "get_accounts_clans", 
    "get_accounts_info", 
    "get_accounts_names", 
    "get_alive_status", 
    "get_best_replays", 
    "get_clan_applications", 
    "get_clan_favorite_attributes", 
    "get_clan_globalmap_stats", 
    "get_clan_invites", 
    "get_clan_invites_count_since", 
    "get_clan_members", 
    "get_clan_provinces", 
    "get_clan_supply_quests", 
    "get_clans_info", 
    "get_clans_ratings", 
    "get_events_data", 
    "get_friend_balance", 
    "get_friend_list", 
    "get_fronts_info", 
    "get_gift_system_state", 
    "get_hangar_flag", 
    "get_ingame_tournaments", 
    "get_inventory_entitlements", 
    "get_inventory_entitlements_v5", 
    "get_leaderboard", 
    "get_loadouts", 
    "get_mapbox_progression", 
    "get_my_event_top", 
    "get_my_leaderboard_position", 
    "get_player_data", 
    "get_player_progression", 
    "get_progression_progress", 
    "get_progression_settings", 
    "get_recommended_clans", 
    "get_replay_link", 
    "get_slot_vehicle_filters", 
    "get_storefront_products", 
    "get_stronghold_info", 
    "get_strongholds_state", 
    "get_strongholds_statistics", 
    "get_teaser", 
    "get_top_replays", 
    "get_uilogging_session", 
    "get_unread_count", 
    "get_w2gt_tips", 
    "get_wgsh_account_unit_info", 
    "get_wgsh_common_unit_info", 
    "get_wgsh_unit_info", 
    "give_leadership", 
    "hof_user_exclude", 
    "hof_user_info", 
    "hof_user_restore", 
    "invite_players", 
    "join_event", 
    "join_room", 
    "kick_player", 
    "leave_event", 
    "leave_mode", 
    "leave_room", 
    "lock_reserve", 
    "login", 
    "logout", 
    "matchmaking_info", 
    "post_clan_supply_quests", 
    "post_find_replay", 
    "post_gather_friend_ny_resources", 
    "post_gift_system_gift", 
    "purchase_progression_stage", 
    "put_best_friend", 
    "request_authorized_survey_url", 
    "search_clans", 
    "select_mapbox_crewbook", 
    "send_teaser", 
    "set_equipment_commander", 
    "set_open", 
    "set_readiness", 
    "set_slot_vehicle_type_filter", 
    "set_slot_vehicles_filter", 
    "set_vehicle", 
    "stop_players_matching", 
    "take_away_leadership", 
    "unassign_player", 
    "unlock_reserve", 
    "user_ranked_position", 
    "user_ranked_year_position", 
    "wgsh_event_clan_info", 
    "wgsh_event_get_frozen_vehicles", 
    "wgsh_event_settings", 
    "wgsh_event_unfreeze_vehicle"
  ], 
  "bases": [
    "client_request_lib.data_sources.base.BaseDataAccessor"
  ]
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor._GatewayDataAccessor__prepare_jwt_header

- Kind: method
- Signature: (self, jwt_token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jwt_token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor._apply_converters

- Kind: method
- Signature: (self, data, converters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "converters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor._get_formatted_language_code

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor._preprocess_callback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "converters"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor._request_data

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "callback", 
      "url", 
      "get_data", 
      "method", 
      "post_data", 
      "headers", 
      "converters"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "GET", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.accept_application

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "application_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.accept_invite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "invite_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.account_statistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "account_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.agate_v4_fetch_product_list_state

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "request_data", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.agate_v6_get_user_subscriptions3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "request_data", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.assign_player

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "account_to_assign", 
      "slot_id_to_assign", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.bulk_decline_invites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "invite_ids", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.buy_storefront_product

- Kind: method
- Signature: (self, callback, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.claim_quest_rewards

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.clan_statistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.client_promo_log

- Kind: method
- Signature: (self, callback, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.complete_survey

- Kind: method
- Signature: (self, callback, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "surveyData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.craftmachine_modules_info

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.create_applications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_ids", 
      "comment", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.create_invites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_id", 
      "account_ids", 
      "comment", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.decline_application

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "application_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.decline_invite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "invite_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.delete_best_friend

- Kind: method
- Signature: (self, callback, spa_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "spa_id"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_account_applications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "callback", 
      "fields", 
      "statuses", 
      "get_total_count", 
      "limit", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_account_applications_count_since

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "account_id", 
      "since"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_account_attribute_by_prefix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "attr_prefix", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_account_invites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "callback", 
      "fields", 
      "statuses", 
      "get_total_count", 
      "limit", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_accounts_clans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "account_ids", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_accounts_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "account_ids", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_accounts_names

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "account_ids", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_alive_status

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_best_replays

- Kind: method
- Signature: (self, callback, jwt_token, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "jwt_token"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_applications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_id", 
      "fields", 
      "statuses", 
      "get_total_count", 
      "limit", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_favorite_attributes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_globalmap_stats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_invites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_id", 
      "fields", 
      "statuses", 
      "get_total_count", 
      "limit", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_invites_count_since

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_id", 
      "since"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_members

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_provinces

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_supply_quests

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clans_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_ids", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clans_ratings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_ids", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_events_data

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_friend_balance

- Kind: method
- Signature: (self, callback, spa_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "spa_id"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_friend_list

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_fronts_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "front_names", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_gift_system_state

- Kind: method
- Signature: (self, callback, req_event_ids)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "req_event_ids"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_hangar_flag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_ingame_tournaments

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_inventory_entitlements

- Kind: method
- Signature: (self, callback, entitlement_codes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "entitlement_codes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_inventory_entitlements_v5

- Kind: method
- Signature: (self, callback, entitlementsFilter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "entitlementsFilter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_leaderboard

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "callback", 
      "event_id", 
      "page_number", 
      "leaderboard_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_loadouts

- Kind: method
- Signature: (self, callback, client_cache_updated_at, loadout_types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "client_cache_updated_at", 
      "loadout_types"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_mapbox_progression

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_my_event_top

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "event_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_my_leaderboard_position

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "callback", 
      "event_id", 
      "leaderboard_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_player_data

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_player_progression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "callback", 
      "event_id", 
      "leaderboard_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_progression_progress

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_progression_settings

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_recommended_clans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "callback", 
      "get_total_count", 
      "fields", 
      "offset", 
      "limit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_replay_link

- Kind: method
- Signature: (self, callback, jwt_token, replay_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "jwt_token", 
      "replay_id"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_slot_vehicle_filters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_storefront_products

- Kind: method
- Signature: (self, callback, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_stronghold_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_strongholds_state

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_strongholds_statistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_teaser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "additionalData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_top_replays

- Kind: method
- Signature: (self, callback, jwt_token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "jwt_token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_uilogging_session

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_unread_count

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "additionalData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_w2gt_tips

- Kind: method
- Signature: (self, callback, headers, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "headers", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_wgsh_account_unit_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "rev", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_wgsh_common_unit_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "rev", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.get_wgsh_unit_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "rev", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.give_leadership

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "target_account_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 972, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.hof_user_exclude

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.hof_user_info

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.hof_user_restore

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.invite_players

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "accounts_to_invite", 
      "comment", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 904, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.join_event

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "event_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.join_room

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.kick_player

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "account_to_kick", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.leave_event

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "event_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.leave_mode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.leave_room

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1017, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.lock_reserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "reserve_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.login

- Kind: method
- Signature: (self, callback, account_id, spa_token, jwt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "callback", 
      "account_id", 
      "spa_token", 
      "jwt"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.logout

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.matchmaking_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.post_clan_supply_quests

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.post_find_replay

- Kind: method
- Signature: (self, callback, jwt_token, replay_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "jwt_token", 
      "replay_name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.post_gather_friend_ny_resources

- Kind: method
- Signature: (self, callback, spa_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "spa_id"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.post_gift_system_gift

- Kind: method
- Signature: (self, callback, entitlement_code, receiver_id, meta_info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "callback", 
      "entitlement_code", 
      "receiver_id", 
      "meta_info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.purchase_progression_stage

- Kind: method
- Signature: (self, callback, region_number, expected_price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "region_number", 
      "expected_price"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.put_best_friend

- Kind: method
- Signature: (self, callback, spa_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "spa_id"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.request_authorized_survey_url

- Kind: method
- Signature: (self, callback, mapURL)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "mapURL"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.search_clans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "callback", 
      "search", 
      "get_total_count", 
      "fields", 
      "offset", 
      "limit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.select_mapbox_crewbook

- Kind: method
- Signature: (self, callback, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.send_teaser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "promo_id", 
      "additionalData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.set_equipment_commander

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "target_account_id", 
      "role", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.set_open

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "is_open", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.set_readiness

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "is_ready", 
      "reset_vehicle", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.set_slot_vehicle_type_filter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "slot_idx", 
      "vehicle_types", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.set_slot_vehicles_filter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "slot_idx", 
      "vehicles", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.set_vehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "vehicle_cd", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.stop_players_matching

- Kind: method
- Signature: (self, callback, periphery_id, unit_server_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.take_away_leadership

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1047, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.unassign_player

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "account_to_unassign", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.unlock_reserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "reserve_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.user_ranked_position

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.user_ranked_year_position

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.wgsh_event_clan_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.wgsh_event_get_frozen_vehicles

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.wgsh_event_settings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.GatewayDataAccessor.wgsh_event_unfreeze_vehicle

- Kind: method
- Signature: (self, callback, playerSpaID, vehicleCD, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.gateway.GatewayDataAccessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "callback", 
      "playerSpaID", 
      "vehicleCD", 
      "price"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.gateway.datetime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.


Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

### client_request_lib.data_sources.gateway.dt_time

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

time([hour[, minute[, second[, microsecond[, tzinfo]]]]]) --> a time object

All arguments are optional. tzinfo may be None, or an instance of
a tzinfo subclass. The remaining arguments may be ints or longs.


Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "dst", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "replace", 
    "resolution", 
    "second", 
    "strftime", 
    "tzinfo", 
    "tzname", 
    "utcoffset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### client_request_lib.data_sources.gateway.from_iso

- Kind: function
- Signature: (iso_date)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "iso_date"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.get_error_from_response

- Kind: function
- Signature: (response_code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "response_code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.timedelta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Difference between two datetime values.

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "days", 
    "max", 
    "microseconds", 
    "min", 
    "resolution", 
    "seconds", 
    "total_seconds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### client_request_lib.data_sources.gateway.timestamp_to_datetime

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/gateway.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.gateway.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor._GatewayDataAccessor__prepare_jwt_header (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor._apply_converters (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor._get_formatted_language_code (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor._preprocess_callback (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor._request_data (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.accept_application (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.accept_invite (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.account_statistics (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.agate_v4_fetch_product_list_state (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.agate_v6_get_user_subscriptions3 (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.assign_player (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.bulk_decline_invites (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.buy_storefront_product (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.claim_quest_rewards (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.clan_statistics (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.client_promo_log (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.complete_survey (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.craftmachine_modules_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.create_applications (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.create_invites (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.decline_application (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.decline_invite (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.delete_best_friend (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_account_applications (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_account_applications_count_since (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_account_attribute_by_prefix (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_account_invites (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_accounts_clans (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_accounts_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_accounts_names (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_alive_status (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_best_replays (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_applications (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_favorite_attributes (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_globalmap_stats (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_invites (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_invites_count_since (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_members (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_provinces (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clan_supply_quests (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clans_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_clans_ratings (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_events_data (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_friend_balance (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_friend_list (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_fronts_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_gift_system_state (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_hangar_flag (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_ingame_tournaments (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_inventory_entitlements (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_inventory_entitlements_v5 (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_leaderboard (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_loadouts (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_mapbox_progression (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_my_event_top (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_my_leaderboard_position (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_player_data (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_player_progression (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_progression_progress (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_progression_settings (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_recommended_clans (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_replay_link (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_slot_vehicle_filters (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_storefront_products (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_stronghold_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_strongholds_state (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_strongholds_statistics (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_teaser (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_top_replays (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_uilogging_session (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_unread_count (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_w2gt_tips (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_wgsh_account_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_wgsh_common_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.get_wgsh_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.give_leadership (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.hof_user_exclude (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.hof_user_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.hof_user_restore (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.invite_players (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.join_event (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.join_room (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.kick_player (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.leave_event (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.leave_mode (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.leave_room (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.lock_reserve (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.login (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.logout (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.matchmaking_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.post_clan_supply_quests (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.post_find_replay (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.post_gather_friend_ny_resources (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.post_gift_system_gift (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.purchase_progression_stage (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.put_best_friend (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.request_authorized_survey_url (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.search_clans (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.select_mapbox_crewbook (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.send_teaser (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.set_equipment_commander (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.set_open (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.set_readiness (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.set_slot_vehicle_type_filter (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.set_slot_vehicles_filter (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.set_vehicle (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.stop_players_matching (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.take_away_leadership (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.unassign_player (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.unlock_reserve (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.user_ranked_position (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.user_ranked_year_position (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.wgsh_event_clan_info (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.wgsh_event_get_frozen_vehicles (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.wgsh_event_settings (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.gateway.GatewayDataAccessor.wgsh_event_unfreeze_vehicle (Runtime class dictionary)
- client_request_lib.data_sources.gateway.GatewayDataAccessor — INHERITS → client_request_lib.data_sources.base.BaseDataAccessor (Runtime class __bases__)
- client_request_lib.data_sources.gateway.datetime — INHERITS → datetime.date (Runtime class __bases__)
- client_request_lib.data_sources.gateway.dt_time — INHERITS → __builtin__.object (Runtime class __bases__)
- client_request_lib.data_sources.gateway.timedelta — INHERITS → __builtin__.object (Runtime class __bases__)
- client_request_lib.data_sources.gateway — IMPORTS → client_request_lib.data_sources.base (Runtime module namespace reference)
- client_request_lib.data_sources.gateway — IMPORTS → client_request_lib.exceptions (Runtime module namespace reference)
- client_request_lib.data_sources.gateway — IMPORTS → future.moves.urllib.parse (Runtime module namespace reference)
- client_request_lib.data_sources.gateway — IMPORTS → json (Runtime module namespace reference)
- client_request_lib.data_sources.gateway — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)
- client_request_lib.data_sources.gateway — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:34Z | runtime_introspection | Read-only REPL inventory: 126 symbols and 126 relationships.
