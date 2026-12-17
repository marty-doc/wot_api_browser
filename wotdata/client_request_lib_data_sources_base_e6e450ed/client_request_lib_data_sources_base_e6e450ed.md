# client_request_lib.data_sources.base runtime API

- Module: client_request_lib.data_sources.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:32Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### client_request_lib.data_sources.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ABCMeta", 
    "BaseDataAccessor", 
    "absolute_import", 
    "abstractmethod", 
    "with_metaclass"
  ]
}

### client_request_lib.data_sources.base.ABCMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_invalidation_counter", 
    "_dump_registry", 
    "register"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

### client_request_lib.data_sources.base.ABCMeta._dump_registry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.ABCMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "file"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/abc.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.ABCMeta.register

- Kind: method
- Signature: (cls, subclass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.ABCMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subclass"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/abc.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get_account_applications_count_since", 
    "get_account_invites", 
    "get_accounts_clans", 
    "get_accounts_info", 
    "get_accounts_names", 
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
    "get_stronghold_info", 
    "get_strongholds_state", 
    "get_strongholds_statistics", 
    "login", 
    "logout", 
    "search_clans"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_account_applications_count_since

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_account_invites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "callback", 
      "fields", 
      "statuses", 
      "offset", 
      "limit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "0", 
      "18"
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_accounts_clans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_accounts_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_accounts_names

- Kind: method
- Signature: (self, callback, account_ids)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "account_ids"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_clan_applications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_id", 
      "fields", 
      "statuses", 
      "offset", 
      "limit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "0", 
      "18"
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_clan_favorite_attributes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_clan_globalmap_stats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_clan_invites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "callback", 
      "clan_id", 
      "fields", 
      "statuses", 
      "offset", 
      "limit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "0", 
      "18"
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_clan_invites_count_since

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_clan_members

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_clan_provinces

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_clans_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_clans_ratings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_fronts_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_stronghold_info

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_strongholds_state

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.get_strongholds_statistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.login

- Kind: method
- Signature: (self, callback, account_id, spa_token, jwt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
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
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.logout

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.BaseDataAccessor.search_clans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "client_request_lib.data_sources.base.BaseDataAccessor", 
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
      "0", 
      "18"
    ], 
    "filename": "scripts/client_common/client_request_lib/data_sources/base.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.abstractmethod

- Kind: function
- Signature: (funcobj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "funcobj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/abc.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### client_request_lib.data_sources.base.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/patched_future.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- client_request_lib.data_sources.base.ABCMeta — DECLARES_METHOD → client_request_lib.data_sources.base.ABCMeta._dump_registry (Runtime class dictionary)
- client_request_lib.data_sources.base.ABCMeta — DECLARES_METHOD → client_request_lib.data_sources.base.ABCMeta.register (Runtime class dictionary)
- client_request_lib.data_sources.base.ABCMeta — INHERITS → __builtin__.type (Runtime class __bases__)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_account_applications_count_since (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_account_invites (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_accounts_clans (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_accounts_info (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_accounts_names (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_clan_applications (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_clan_favorite_attributes (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_clan_globalmap_stats (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_clan_invites (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_clan_invites_count_since (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_clan_members (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_clan_provinces (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_clans_info (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_clans_ratings (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_fronts_info (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_stronghold_info (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_strongholds_state (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.get_strongholds_statistics (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.login (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.logout (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — DECLARES_METHOD → client_request_lib.data_sources.base.BaseDataAccessor.search_clans (Runtime class dictionary)
- client_request_lib.data_sources.base.BaseDataAccessor — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:32Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 25 relationships.
