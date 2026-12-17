# client_request_lib.data_sources.fake runtime API

- Module: client_request_lib.data_sources.fake
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:33Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### client_request_lib.data_sources.fake

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "EXAMPLES", 
    "FakeDataAccessor", 
    "_doResponse", 
    "absolute_import", 
    "base", 
    "datetime", 
    "dt_time", 
    "exceptions", 
    "fake_method", 
    "get_gift_system_state", 
    "get_uilogging_session", 
    "paginated_method", 
    "post_gift_system_gift", 
    "random", 
    "string", 
    "time", 
    "time_utils", 
    "timedelta", 
    "viewitems", 
    "wraps"
  ]
}

### client_request_lib.data_sources.fake.FakeDataAccessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 72, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_compare_keys", 
    "_filter_data", 
    "_request_data", 
    "accept_application", 
    "accept_invite", 
    "account_statistics", 
    "assign_player", 
    "bulk_decline_invites", 
    "clan_statistics", 
    "create_applications", 
    "create_invites", 
    "decline_application", 
    "decline_invite", 
    "get_account_applications", 
    "get_account_applications_count_since", 
    "get_account_attribute_by_prefix", 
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
    "get_events_data", 
    "get_fronts_info", 
    "get_gift_system_state", 
    "get_hangar_flag", 
    "get_inventory_entitlements", 
    "get_inventory_entitlements_v5", 
    "get_mapbox_progression", 
    "get_recommended_clans", 
    "get_stronghold_info", 
    "get_strongholds_state", 
    "get_strongholds_statistics", 
    "get_teaser", 
    "get_uilogging_session", 
    "get_unread_count", 
    "get_wgsh_account_unit_info", 
    "get_wgsh_common_unit_info", 
    "get_wgsh_unit_info", 
    "give_equipment_commander", 
    "give_leadership", 
    "invite_players", 
    "join_room", 
    "kick_player", 
    "leave_room", 
    "lock_reserve", 
    "login", 
    "logout", 
    "post_gift_system_gift", 
    "requests_before_logout", 
    "search_clans", 
    "send_teaser", 
    "set_data", 
    "set_open", 
    "set_readiness", 
    "set_vehicle", 
    "take_away_leadership", 
    "unassign_player", 
    "unlock_reserve", 
    "user_season_statistics"
  ], 
  "bases": [
    "client_request_lib.data_sources.base.BaseDataAccessor"
  ]
}

### client_request_lib.data_sources.fake.FakeDataAccessor._compare_keys

- Kind: method
- Signature: (self, example, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "example", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor._filter_data

- Kind: method
- Signature: (self, data, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "fields"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor._request_data

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "section", 
      "entity_id", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.accept_application

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.accept_invite

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.account_statistics

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.assign_player

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.bulk_decline_invites

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.clan_statistics

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.create_applications

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.create_invites

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.decline_application

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.decline_invite

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_account_applications

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_account_applications_count_since

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_account_attribute_by_prefix

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_account_invites

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_accounts_clans

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_accounts_info

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_accounts_names

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_alive_status

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_applications

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_favorite_attributes

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_globalmap_stats

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_invites

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_invites_count_since

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_members

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_provinces

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clans_info

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_clans_ratings

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_events_data

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_fronts_info

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_gift_system_state

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_hangar_flag

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_inventory_entitlements

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_inventory_entitlements_v5

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_mapbox_progression

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_recommended_clans

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_stronghold_info

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_strongholds_state

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_strongholds_statistics

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_teaser

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_uilogging_session

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_unread_count

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_wgsh_account_unit_info

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_wgsh_common_unit_info

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.get_wgsh_unit_info

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.give_equipment_commander

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.give_leadership

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.invite_players

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.join_room

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.kick_player

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.leave_room

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.lock_reserve

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.login

- Kind: method
- Signature: (self, callback, account_id, spa_token, jwt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "callback", 
      "account_id", 
      "spa_token", 
      "jwt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.logout

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.post_gift_system_gift

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.search_clans

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.send_teaser

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.set_data

- Kind: method
- Signature: (self, section, entity_id, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "section", 
      "entity_id", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.set_open

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.set_readiness

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.set_vehicle

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.take_away_leadership

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.unassign_player

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.unlock_reserve

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.FakeDataAccessor.user_season_statistics

- Kind: method
- Signature: (self, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.fake.FakeDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake._doResponse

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
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.fake.datetime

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

### client_request_lib.data_sources.fake.dt_time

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

### client_request_lib.data_sources.fake.fake_method

- Kind: function
- Signature: (example)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "example"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.fake.get_gift_system_state

- Kind: function
- Signature: (req_event_ids)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "req_event_ids"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.fake.get_uilogging_session

- Kind: function
- Signature: (*_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### client_request_lib.data_sources.fake.paginated_method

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
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.fake.post_gift_system_gift

- Kind: function
- Signature: (*_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/fake.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### client_request_lib.data_sources.fake.timedelta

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

### client_request_lib.data_sources.fake.viewitems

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

### client_request_lib.data_sources.fake.wraps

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

- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor._compare_keys (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor._filter_data (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor._request_data (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.accept_application (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.accept_invite (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.account_statistics (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.assign_player (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.bulk_decline_invites (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.clan_statistics (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.create_applications (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.create_invites (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.decline_application (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.decline_invite (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_account_applications (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_account_applications_count_since (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_account_attribute_by_prefix (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_account_invites (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_accounts_clans (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_accounts_info (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_accounts_names (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_alive_status (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_applications (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_favorite_attributes (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_globalmap_stats (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_invites (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_invites_count_since (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_members (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_clan_provinces (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_clans_info (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_clans_ratings (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_events_data (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_fronts_info (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_gift_system_state (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_hangar_flag (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_inventory_entitlements (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_inventory_entitlements_v5 (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_mapbox_progression (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_recommended_clans (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_stronghold_info (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_strongholds_state (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_strongholds_statistics (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_teaser (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_uilogging_session (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_unread_count (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_wgsh_account_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_wgsh_common_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.get_wgsh_unit_info (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.give_equipment_commander (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.give_leadership (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.invite_players (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.join_room (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.kick_player (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.leave_room (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.lock_reserve (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.login (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.logout (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.post_gift_system_gift (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.search_clans (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.send_teaser (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.set_data (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.set_open (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.set_readiness (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.set_vehicle (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.take_away_leadership (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.unassign_player (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.unlock_reserve (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.fake.FakeDataAccessor.user_season_statistics (Runtime class dictionary)
- client_request_lib.data_sources.fake.FakeDataAccessor — INHERITS → client_request_lib.data_sources.base.BaseDataAccessor (Runtime class __bases__)
- client_request_lib.data_sources.fake.datetime — INHERITS → datetime.date (Runtime class __bases__)
- client_request_lib.data_sources.fake.dt_time — INHERITS → __builtin__.object (Runtime class __bases__)
- client_request_lib.data_sources.fake.timedelta — INHERITS → __builtin__.object (Runtime class __bases__)
- client_request_lib.data_sources.fake — IMPORTS → client_request_lib.data_sources.base (Runtime module namespace reference)
- client_request_lib.data_sources.fake — IMPORTS → client_request_lib.exceptions (Runtime module namespace reference)
- client_request_lib.data_sources.fake — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- client_request_lib.data_sources.fake — IMPORTS → random (Runtime module namespace reference)
- client_request_lib.data_sources.fake — IMPORTS → string (Runtime module namespace reference)
- client_request_lib.data_sources.fake — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:33Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 77 relationships.
