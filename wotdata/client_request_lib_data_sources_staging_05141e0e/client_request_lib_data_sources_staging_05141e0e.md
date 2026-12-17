# client_request_lib.data_sources.staging runtime API

- Module: client_request_lib.data_sources.staging
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:36Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### client_request_lib.data_sources.staging

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ERROR_MAP", 
    "EXAMPLES", 
    "SUCCESS_STATUSES", 
    "StagingDataAccessor", 
    "_doResponse", 
    "absolute_import", 
    "base", 
    "convert_data", 
    "datetime", 
    "dt_time", 
    "exceptions", 
    "from_iso", 
    "functools", 
    "generate_docstring_mapping", 
    "get_clan_error", 
    "get_exporter_error", 
    "get_global_map_error", 
    "get_ratings_error", 
    "get_spa_error", 
    "get_stronghold_error", 
    "get_wgsh_error", 
    "groupby", 
    "json", 
    "mapped_fields", 
    "preprocess_callback", 
    "timestamp_to_datetime", 
    "translate_field_names", 
    "urlencode", 
    "viewitems", 
    "wraps"
  ]
}

### client_request_lib.data_sources.staging.StagingDataAccessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_pack_promo_params", 
    "_request_data", 
    "accept_application", 
    "accept_invite", 
    "account_statistics", 
    "assign_player", 
    "bulk_decline_invites", 
    "clan_statistics", 
    "client_promo_log", 
    "create_applications", 
    "create_invites", 
    "decline_application", 
    "decline_invite", 
    "get_account_applications", 
    "get_account_applications_count_since", 
    "get_account_invites", 
    "get_accounts_clans", 
    "get_accounts_info", 
    "get_accounts_names", 
    "get_alive_status", 
    "get_clan_applications", 
    "get_clan_favorite_attributes", 
    "get_clan_globalmap_stats", 
    "get_clan_invites", 
    "get_clan_invites_count_since", 
    "get_clan_members", 
    "get_clan_provinces", 
    "get_clans_info", 
    "get_clans_ratings", 
    "get_fronts_info", 
    "get_recommended_clans", 
    "get_stronghold_info", 
    "get_strongholds_state", 
    "get_strongholds_statistics", 
    "get_teaser", 
    "get_unread_count", 
    "get_wgsh_account_unit_info", 
    "get_wgsh_common_unit_info", 
    "get_wgsh_unit_info", 
    "give_leadership", 
    "invite_players", 
    "join_room", 
    "kick_player", 
    "leave_room", 
    "lock_reserve", 
    "login", 
    "logout", 
    "requests_before_logout", 
    "search_clans", 
    "send_teaser", 
    "set_equipment_commander", 
    "set_open", 
    "set_readiness", 
    "set_vehicle", 
    "take_away_leadership", 
    "unassign_player", 
    "unlock_reserve", 
    "user_ranked_position", 
    "user_ranked_year_position", 
    "wgsh_event_clan_info", 
    "wgsh_event_get_frozen_vehicles", 
    "wgsh_event_settings"
  ], 
  "bases": [
    "client_request_lib.data_sources.base.BaseDataAccessor"
  ]
}

### client_request_lib.data_sources.staging.StagingDataAccessor._pack_promo_params

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 2004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor._request_data

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "callback", 
      "service", 
      "url", 
      "method", 
      "postData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "GET", 
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.accept_application

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.accept_invite

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.account_statistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.assign_player

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "callback", 
      "periphery_id", 
      "unit_server_id", 
      "account_to_assign", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.bulk_decline_invites

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.clan_statistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.client_promo_log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "data", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.create_applications

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.create_invites

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.decline_application

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.decline_invite

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_account_applications

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_account_applications_count_since

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_account_invites

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_accounts_clans

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_accounts_info

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_accounts_names

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_alive_status

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_applications

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_favorite_attributes

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_globalmap_stats

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_invites

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_invites_count_since

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_members

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_provinces

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clans_info

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_clans_ratings

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_fronts_info

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_recommended_clans

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_stronghold_info

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_strongholds_state

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_strongholds_statistics

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_teaser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_unread_count

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1978, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_wgsh_account_unit_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_wgsh_common_unit_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.get_wgsh_unit_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.give_leadership

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.invite_players

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.join_room

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.kick_player

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.leave_room

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.lock_reserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.login

- Kind: method
- Signature: (self, callback, account_id, spa_token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "account_id", 
      "spa_token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.logout

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.search_clans

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.send_teaser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "promo_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1960, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.set_equipment_commander

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.set_open

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.set_readiness

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.set_vehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.take_away_leadership

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.unassign_player

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.unlock_reserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.user_ranked_position

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.user_ranked_year_position

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.wgsh_event_clan_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.wgsh_event_get_frozen_vehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.StagingDataAccessor.wgsh_event_settings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.staging.StagingDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging._doResponse

- Kind: function
- Signature: (callback, result, status_code, response_code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "callback", 
      "result", 
      "status_code", 
      "response_code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.convert_data

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data_mapping", 
      "paginated"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.datetime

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

### client_request_lib.data_sources.staging.dt_time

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

### client_request_lib.data_sources.staging.from_iso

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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.generate_docstring_mapping

- Kind: function
- Signature: (field_mapping)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "field_mapping"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.get_clan_error

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.get_exporter_error

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.get_global_map_error

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.get_ratings_error

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.get_spa_error

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.get_stronghold_error

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.get_wgsh_error

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.groupby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

groupby(iterable[, keyfunc]) -> create an iterator which returns
(key, sub-iterator) grouped by each value of key(value).


Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### client_request_lib.data_sources.staging.mapped_fields

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "field_mapping", 
      "paginated", 
      "accept_fields_argument"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.preprocess_callback

- Kind: function
- Signature: (callback, service)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "callback", 
      "service"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.timestamp_to_datetime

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
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.translate_field_names

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "response", 
      "field_mapping", 
      "requested_fields"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/staging.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.urlencode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "query", 
      "doseq"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.staging.viewitems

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

### client_request_lib.data_sources.staging.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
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

- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor._pack_promo_params (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor._request_data (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.accept_application (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.accept_invite (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.account_statistics (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.assign_player (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.bulk_decline_invites (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.clan_statistics (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.client_promo_log (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.create_applications (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.create_invites (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.decline_application (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.decline_invite (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_account_applications (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_account_applications_count_since (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_account_invites (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_accounts_clans (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_accounts_info (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_accounts_names (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_alive_status (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_applications (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_favorite_attributes (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_globalmap_stats (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_invites (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_invites_count_since (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_members (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_clan_provinces (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_clans_info (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_clans_ratings (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_fronts_info (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_recommended_clans (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_stronghold_info (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_strongholds_state (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_strongholds_statistics (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_teaser (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_unread_count (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_wgsh_account_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_wgsh_common_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.get_wgsh_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.give_leadership (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.invite_players (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.join_room (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.kick_player (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.leave_room (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.lock_reserve (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.login (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.logout (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.search_clans (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.send_teaser (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.set_equipment_commander (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.set_open (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.set_readiness (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.set_vehicle (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.take_away_leadership (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.unassign_player (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.unlock_reserve (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.user_ranked_position (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.user_ranked_year_position (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.wgsh_event_clan_info (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.wgsh_event_get_frozen_vehicles (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.staging.StagingDataAccessor.wgsh_event_settings (Runtime class dictionary)
- client_request_lib.data_sources.staging.StagingDataAccessor — INHERITS → client_request_lib.data_sources.base.BaseDataAccessor (Runtime class __bases__)
- client_request_lib.data_sources.staging.datetime — INHERITS → datetime.date (Runtime class __bases__)
- client_request_lib.data_sources.staging.dt_time — INHERITS → __builtin__.object (Runtime class __bases__)
- client_request_lib.data_sources.staging.groupby — INHERITS → __builtin__.object (Runtime class __bases__)
- client_request_lib.data_sources.staging — IMPORTS → client_request_lib.data_sources.base (Runtime module namespace reference)
- client_request_lib.data_sources.staging — IMPORTS → client_request_lib.exceptions (Runtime module namespace reference)
- client_request_lib.data_sources.staging — IMPORTS → functools (Runtime module namespace reference)
- client_request_lib.data_sources.staging — IMPORTS → json (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:36Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 69 relationships.
