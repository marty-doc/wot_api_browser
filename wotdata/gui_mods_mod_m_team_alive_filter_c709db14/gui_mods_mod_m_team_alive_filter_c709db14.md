# gui.mods.mod_m_team_alive_filter runtime API

- Module: gui.mods.mod_m_team_alive_filter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:29Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.mods.mod_m_team_alive_filter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "BigWorld", 
    "KEY_CODE_ZERO", 
    "LOG_ERRORS", 
    "OUTPUT_FILES", 
    "POLL_INTERVAL", 
    "SHARED_DIR", 
    "_BASE_DIR", 
    "_BATTLE_TOKEN", 
    "_HOOKED", 
    "_RECORDS", 
    "_RUNNING", 
    "_TEAM", 
    "_VEHICLE_IDS", 
    "_begin_collection", 
    "_clear_team_file", 
    "_ensure_shared_dir", 
    "_file_path", 
    "_get_allied_vehicle_ids", 
    "_get_team", 
    "_is_battle_active", 
    "_log_error", 
    "_on_key_down", 
    "_player", 
    "_poll", 
    "_try_install_key_hook", 
    "_valid_position", 
    "_write_records", 
    "os", 
    "tempfile", 
    "traceback"
  ]
}

### gui.mods.mod_m_team_alive_filter.KEY_CODE_ZERO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_m_team_alive_filter.LOG_ERRORS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_m_team_alive_filter.POLL_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_team_alive_filter.SHARED_DIR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_team_alive_filter._BASE_DIR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_team_alive_filter._BATTLE_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_m_team_alive_filter._HOOKED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_m_team_alive_filter._RUNNING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_m_team_alive_filter._TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_m_team_alive_filter._begin_collection

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_alive_filter._clear_team_file

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_alive_filter._ensure_shared_dir

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_alive_filter._file_path

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_alive_filter._get_allied_vehicle_ids

- Kind: function
- Signature: (player, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_alive_filter._get_team

- Kind: function
- Signature: (player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_alive_filter._is_battle_active

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_alive_filter._log_error

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_alive_filter._on_key_down

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_alive_filter._player

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_alive_filter._poll

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_alive_filter._try_install_key_hook

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_alive_filter._valid_position

- Kind: function
- Signature: (position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_alive_filter._write_records

- Kind: function
- Signature: ()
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

- gui.mods.mod_m_team_alive_filter — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.mods.mod_m_team_alive_filter — IMPORTS → os (Runtime module namespace reference)
- gui.mods.mod_m_team_alive_filter — IMPORTS → tempfile (Runtime module namespace reference)
- gui.mods.mod_m_team_alive_filter — IMPORTS → traceback (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:29Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 4 relationships.
