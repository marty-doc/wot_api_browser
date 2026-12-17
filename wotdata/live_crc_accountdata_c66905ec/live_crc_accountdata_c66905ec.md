# live_crc_accountdata runtime API

- Module: live_crc_accountdata
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:33Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### live_crc_accountdata

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "INCLUDE", 
    "absolute_import", 
    "accountDataDelPersistent", 
    "accountDataExtractPersistent", 
    "accountDataGetDiffForPersistent", 
    "accountDataMergePersistent", 
    "accountDataPersistentHash", 
    "accountPersistentCacheDataScheme", 
    "gen_delSubkeys_fn", 
    "gen_extract_fn", 
    "gen_livehash_fn", 
    "gen_mergeCache_fn"
  ]
}

### live_crc_accountdata.accountDataDelPersistent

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
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc_accountdata.accountDataExtractPersistent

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
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc_accountdata.accountDataGetDiffForPersistent

- Kind: function
- Signature: (diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/live_crc_accountdata.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc_accountdata.accountDataMergePersistent

- Kind: function
- Signature: (data, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data", 
      "cache"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc_accountdata.accountDataPersistentHash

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
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc_accountdata.gen_delSubkeys_fn

- Kind: function
- Signature: (use={})
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "use"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.dict>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc_accountdata.gen_extract_fn

- Kind: function
- Signature: (use={})
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "use"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.dict>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc_accountdata.gen_livehash_fn

- Kind: function
- Signature: (use={})
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "use"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.dict>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc_accountdata.gen_mergeCache_fn

- Kind: function
- Signature: (overwrite=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "overwrite"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 603, 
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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:33Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 0 relationships.
