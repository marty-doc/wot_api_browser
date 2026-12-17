# gui.mods.mod_m_team_ram_markers runtime API

- Module: gui.mods.mod_m_team_ram_markers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:58Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### gui.mods.mod_m_team_ram_markers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

WoT client mod: own-team position sync and enemy-team visualization.
Python 2.7 client runtime.


Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "BATTLE_WAIT_INTERVAL", 
    "BigWorld", 
    "EXISTS_INTERVAL", 
    "GUI", 
    "HULL_MODEL", 
    "KEY_CODE_ZERO", 
    "LABEL_COLOUR", 
    "LABEL_FONT", 
    "LABEL_HEIGHT_OFFSET", 
    "MARKER_BIT_MASK", 
    "MARKER_STYLE", 
    "MAX_LINE", 
    "MAX_POSITION_SENTINEL", 
    "Math", 
    "NETWORK_CONNECT_TIMEOUT", 
    "NETWORK_IDLE_TIMEOUT", 
    "NETWORK_RETRY_DELAY", 
    "POLL_INTERVAL", 
    "Queue", 
    "SERVER_HOST", 
    "SERVER_PORT", 
    "TEAM_IDS", 
    "TURRET_MODEL", 
    "_ARENA_ID", 
    "_ARENA_TOKEN", 
    "_DB_FOUND", 
    "_DB_RECORDS", 
    "_DB_SEQUENCE", 
    "_ENEMY_VEHICLE_IDS", 
    "_GENERATION", 
    "_HOOKED", 
    "_IN", 
    "_LABELS", 
    "_LineSocket", 
    "_MARKERS", 
    "_MARKER_CONTROLLER", 
    "_MODELS", 
    "_NetworkWorker", 
    "_OUT", 
    "_RECORDS", 
    "_RUNNING", 
    "_STATE_LOCK", 
    "_TEAM", 
    "_VEHICLE_IDS", 
    "_WORKER", 
    "_WORKER_STOP", 
    "_allied_ids", 
    "_arena_id", 
    "_battle_active", 
    "_clear_models", 
    "_collect_poll", 
    "_consume_network", 
    "_create_label", 
    "_create_marker", 
    "_create_model", 
    "_delete_label", 
    "_delete_model", 
    "_enemy_ids", 
    "_ensure_worker", 
    "_get_marker_controller", 
    "_install_hook", 
    "_make_vehicle_record", 
    "_on_key_down", 
    "_player", 
    "_queue", 
    "_remove_vehicle", 
    "_render_enemy_team", 
    "_reset_battle_state", 
    "_start_collection", 
    "_start_visual", 
    "_update_label", 
    "_update_marker", 
    "_valid_position", 
    "_valid_record", 
    "_visual_poll", 
    "_wait_for_battle", 
    "json", 
    "socket", 
    "threading", 
    "time"
  ]
}

### gui.mods.mod_m_team_ram_markers.BATTLE_WAIT_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_team_ram_markers.EXISTS_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_team_ram_markers.HULL_MODEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_team_ram_markers.KEY_CODE_ZERO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_m_team_ram_markers.LABEL_FONT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_team_ram_markers.LABEL_HEIGHT_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_team_ram_markers.MARKER_BIT_MASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_m_team_ram_markers.MARKER_STYLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_team_ram_markers.MAX_LINE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_m_team_ram_markers.MAX_POSITION_SENTINEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_team_ram_markers.NETWORK_CONNECT_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_team_ram_markers.NETWORK_IDLE_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_team_ram_markers.NETWORK_RETRY_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_team_ram_markers.POLL_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_team_ram_markers.SERVER_HOST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_team_ram_markers.SERVER_PORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_m_team_ram_markers.TURRET_MODEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_team_ram_markers._ARENA_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_m_team_ram_markers._ARENA_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_m_team_ram_markers._DB_FOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_m_team_ram_markers._DB_SEQUENCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_m_team_ram_markers._GENERATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_m_team_ram_markers._HOOKED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_m_team_ram_markers._LineSocket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Preserves surplus bytes between newline-delimited TCP responses.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "close", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.mods.mod_m_team_ram_markers._LineSocket.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_team_ram_markers._LineSocket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._LineSocket.request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_team_ram_markers._LineSocket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "request"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._MARKER_CONTROLLER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_m_team_ram_markers._NetworkWorker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Owns the socket and sequence cursor; game objects stay on main thread.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_battle_snapshot", 
    "_connect", 
    "_disconnect", 
    "_request", 
    "run", 
    "set_battle"
  ], 
  "bases": [
    "threading.Thread"
  ]
}

### gui.mods.mod_m_team_ram_markers._NetworkWorker._battle_snapshot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_team_ram_markers._NetworkWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._NetworkWorker._connect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_team_ram_markers._NetworkWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._NetworkWorker._disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_team_ram_markers._NetworkWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._NetworkWorker._request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_team_ram_markers._NetworkWorker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "request"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._NetworkWorker.run

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_team_ram_markers._NetworkWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._NetworkWorker.set_battle

- Kind: method
- Signature: (self, arena, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_team_ram_markers._NetworkWorker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arena", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._RUNNING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_m_team_ram_markers._STATE_LOCK

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_RLock__owner", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_RLock__count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_RLock__block", 
      "type": "thread.lock"
    }
  ], 
  "class": "threading._RLock"
}

### gui.mods.mod_m_team_ram_markers._TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_m_team_ram_markers._WORKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_m_team_ram_markers._WORKER_STOP

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_Event__flag", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_Event__cond", 
      "type": "threading._Condition"
    }
  ], 
  "class": "threading._Event"
}

### gui.mods.mod_m_team_ram_markers._allied_ids

- Kind: function
- Signature: (player, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "player", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._arena_id

- Kind: function
- Signature: (player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "player"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._battle_active

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._clear_models

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._collect_poll

- Kind: function
- Signature: (generation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "generation"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._consume_network

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._create_label

- Kind: function
- Signature: (vehicle_id, position, label_text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle_id", 
      "position", 
      "label_text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._create_marker

- Kind: function
- Signature: (vehicle_id, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle_id", 
      "position"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._create_model

- Kind: function
- Signature: (model_path, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model_path", 
      "position"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._delete_label

- Kind: function
- Signature: (vehicle_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle_id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._delete_model

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._enemy_ids

- Kind: function
- Signature: (player, team)
- Evidence: RUNTIME_INTROSPECTION

Return only IDs explicitly listed on the opposing team in the arena roster.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "player", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._ensure_worker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._get_marker_controller

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._install_hook

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._make_vehicle_record

- Kind: function
- Signature: (player, vehicle_id, entity)
- Evidence: RUNTIME_INTROSPECTION

Build world-space hull/turret centers from the vehicle descriptor.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "player", 
      "vehicle_id", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._on_key_down

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._player

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._queue

- Kind: function
- Signature: (operation, arguments)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "operation", 
      "arguments"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._remove_vehicle

- Kind: function
- Signature: (vehicle_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle_id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._render_enemy_team

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._reset_battle_state

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._start_collection

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._start_visual

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._update_label

- Kind: function
- Signature: (vehicle_id, position, label_text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle_id", 
      "position", 
      "label_text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._update_marker

- Kind: function
- Signature: (vehicle_id, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle_id", 
      "position"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._valid_position

- Kind: function
- Signature: (position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "position"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._valid_record

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Normalize and validate one complete tank record received from server.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "record", 
      "expected_id"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._visual_poll

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_m_team_ram_markers._wait_for_battle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_m_team/ram version/1/mod_m_team_ram_markers.py", 
    "first_line": 853, 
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

- gui.mods.mod_m_team_ram_markers._LineSocket — DECLARES_METHOD → gui.mods.mod_m_team_ram_markers._LineSocket.close (Runtime class dictionary)
- gui.mods.mod_m_team_ram_markers._LineSocket — DECLARES_METHOD → gui.mods.mod_m_team_ram_markers._LineSocket.request (Runtime class dictionary)
- gui.mods.mod_m_team_ram_markers._LineSocket — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mods.mod_m_team_ram_markers._NetworkWorker — DECLARES_METHOD → gui.mods.mod_m_team_ram_markers._NetworkWorker._battle_snapshot (Runtime class dictionary)
- gui.mods.mod_m_team_ram_markers._NetworkWorker — DECLARES_METHOD → gui.mods.mod_m_team_ram_markers._NetworkWorker._connect (Runtime class dictionary)
- gui.mods.mod_m_team_ram_markers._NetworkWorker — DECLARES_METHOD → gui.mods.mod_m_team_ram_markers._NetworkWorker._disconnect (Runtime class dictionary)
- gui.mods.mod_m_team_ram_markers._NetworkWorker — DECLARES_METHOD → gui.mods.mod_m_team_ram_markers._NetworkWorker._request (Runtime class dictionary)
- gui.mods.mod_m_team_ram_markers._NetworkWorker — DECLARES_METHOD → gui.mods.mod_m_team_ram_markers._NetworkWorker.run (Runtime class dictionary)
- gui.mods.mod_m_team_ram_markers._NetworkWorker — DECLARES_METHOD → gui.mods.mod_m_team_ram_markers._NetworkWorker.set_battle (Runtime class dictionary)
- gui.mods.mod_m_team_ram_markers._NetworkWorker — INHERITS → threading.Thread (Runtime class __bases__)
- gui.mods.mod_m_team_ram_markers — EXPOSES_RUNTIME_INSTANCE → threading._Event (Instance found in module global namespace)
- gui.mods.mod_m_team_ram_markers — EXPOSES_RUNTIME_INSTANCE → threading._RLock (Instance found in module global namespace)
- gui.mods.mod_m_team_ram_markers — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.mods.mod_m_team_ram_markers — IMPORTS → GUI (Runtime module namespace reference)
- gui.mods.mod_m_team_ram_markers — IMPORTS → Math (Runtime module namespace reference)
- gui.mods.mod_m_team_ram_markers — IMPORTS → Queue (Runtime module namespace reference)
- gui.mods.mod_m_team_ram_markers — IMPORTS → json (Runtime module namespace reference)
- gui.mods.mod_m_team_ram_markers — IMPORTS → socket (Runtime module namespace reference)
- gui.mods.mod_m_team_ram_markers — IMPORTS → threading (Runtime module namespace reference)
- gui.mods.mod_m_team_ram_markers — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:58Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 20 relationships.
