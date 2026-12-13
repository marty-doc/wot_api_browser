# gui.mods.mod_m_team_sphere_with_marker runtime API

- Module: gui.mods.mod_m_team_sphere_with_marker
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:29Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.mods.mod_m_team_sphere_with_marker

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BigWorld", 
    "LOG_ERRORS", 
    "MARKER_BIT_MASK", 
    "MARKER_STYLE", 
    "Math", 
    "POLL_INTERVAL", 
    "SHARED_DIR", 
    "SPHERE_HEIGHT_OFFSET", 
    "SPHERE_MODEL", 
    "TEAM_FILES", 
    "_BASE_DIR", 
    "_BATTLE_TOKEN", 
    "_ENEMY_IDS", 
    "_GENERATION", 
    "_MARKERS", 
    "_MARKER_CONTROLLER", 
    "_PLAYER_TEAM", 
    "_RUNNING", 
    "_SPHERES", 
    "_clear_spheres", 
    "_create_marker", 
    "_create_sphere", 
    "_ensure_shared_dir", 
    "_get_enemy_ids", 
    "_is_battle_active", 
    "_log_error", 
    "_player", 
    "_player_alive", 
    "_poll", 
    "_read_positions", 
    "_remove_marker", 
    "_remove_sphere", 
    "_start", 
    "_stop", 
    "_update_marker", 
    "_wait_for_battle", 
    "os", 
    "traceback"
  ]
}

### gui.mods.mod_m_team_sphere_with_marker.LOG_ERRORS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_m_team_sphere_with_marker.MARKER_BIT_MASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_m_team_sphere_with_marker.MARKER_STYLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_team_sphere_with_marker.POLL_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_team_sphere_with_marker.SHARED_DIR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_team_sphere_with_marker.SPHERE_HEIGHT_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_team_sphere_with_marker.SPHERE_MODEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_team_sphere_with_marker._BASE_DIR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_team_sphere_with_marker._BATTLE_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_m_team_sphere_with_marker._GENERATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_m_team_sphere_with_marker._MARKER_CONTROLLER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_m_team_sphere_with_marker._PLAYER_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_m_team_sphere_with_marker._RUNNING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_m_team_sphere_with_marker._clear_spheres

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_sphere_with_marker._create_marker

- Kind: function
- Signature: (vehicle_id, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_sphere_with_marker._create_sphere

- Kind: function
- Signature: (vehicle_id, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_sphere_with_marker._ensure_shared_dir

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_sphere_with_marker._get_enemy_ids

- Kind: function
- Signature: (player, own_team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_sphere_with_marker._is_battle_active

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_sphere_with_marker._log_error

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_sphere_with_marker._player

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_sphere_with_marker._player_alive

- Kind: function
- Signature: (player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_sphere_with_marker._poll

- Kind: function
- Signature: (generation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_sphere_with_marker._read_positions

- Kind: function
- Signature: (team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_sphere_with_marker._remove_marker

- Kind: function
- Signature: (vehicle_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_sphere_with_marker._remove_sphere

- Kind: function
- Signature: (vehicle_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_sphere_with_marker._start

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_sphere_with_marker._stop

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_sphere_with_marker._update_marker

- Kind: function
- Signature: (vehicle_id, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_team_sphere_with_marker._wait_for_battle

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

- gui.mods.mod_m_team_sphere_with_marker — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.mods.mod_m_team_sphere_with_marker — IMPORTS → Math (Runtime module namespace reference)
- gui.mods.mod_m_team_sphere_with_marker — IMPORTS → os (Runtime module namespace reference)
- gui.mods.mod_m_team_sphere_with_marker — IMPORTS → traceback (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:29Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 4 relationships.
