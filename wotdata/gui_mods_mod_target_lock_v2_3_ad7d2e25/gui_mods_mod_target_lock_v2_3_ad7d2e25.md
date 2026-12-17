# gui.mods.mod_target_lock_v2_3 runtime API

- Module: gui.mods.mod_target_lock_v2_3
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:01Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### gui.mods.mod_target_lock_v2_3

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Target lock mod with armor-point tracking and lifecycle management.

Compatible target runtime: World of Tanks client using Python 2.7.


Attributes JSON:
{
  "attribute_count": 109, 
  "attribute_names": [
    "ARMOR_POINT_EPSILON", 
    "AvatarInputHandler", 
    "BigWorld", 
    "Keys", 
    "MIN_INCIDENCE_COS", 
    "Math", 
    "TankPartIndexes", 
    "_PENETRATION_PROFILE_UNSET", 
    "_acquire_target", 
    "_battle_active", 
    "_battle_callback_id", 
    "_battle_tick", 
    "_camera_center_ray", 
    "_candidate_path_visible", 
    "_choose_tracking_point", 
    "_clear_target", 
    "_clear_target_armor_data", 
    "_clear_target_hull_data", 
    "_clear_target_turret_data", 
    "_collision_is_part", 
    "_compute_piercing_at_distance", 
    "_custom_shot_point_source", 
    "_death_latched", 
    "_find_best_armor_point", 
    "_find_target", 
    "_first_visible_penetrable_point", 
    "_get_current_shell_piercing", 
    "_get_current_shell_piercing_profile", 
    "_get_gun_rotator", 
    "_get_muzzle_world_position", 
    "_get_player", 
    "_get_vehicle_descriptor", 
    "_hull_center", 
    "_input_class_hooked", 
    "_install_class_input_hook", 
    "_install_shot_point_source", 
    "_is_on_arena", 
    "_is_own_tank_alive", 
    "_is_target_alive", 
    "_is_vehicle_alive", 
    "_lifecycle_callback_id", 
    "_lifecycle_started", 
    "_lifecycle_tick", 
    "_original_input_handle_key_event", 
    "_original_shot_point_source", 
    "_own_life_check_time", 
    "_part_bbox_and_offset", 
    "_poll_reset_key", 
    "_poll_rmb", 
    "_process_reset_key", 
    "_process_rmb", 
    "_read_flag", 
    "_refresh_target_coordinates", 
    "_refresh_target_hull_coordinates", 
    "_refresh_target_turret_coordinates", 
    "_reset_aiming_point", 
    "_reset_key_event_seen", 
    "_reset_key_was_down", 
    "_restore_class_input_hook", 
    "_restore_shot_point_source", 
    "_rmb_event_seen", 
    "_rmb_reset", 
    "_rmb_was_down", 
    "_rotator", 
    "_schedule_battle_tick", 
    "_schedule_lifecycle_tick", 
    "_search_and_set_armor_point", 
    "_set_target", 
    "_start_battle", 
    "_stop_battle", 
    "_target", 
    "_target_armor_point", 
    "_target_hull_point", 
    "_target_id", 
    "_target_last_armor_search", 
    "_target_last_life_check", 
    "_target_point", 
    "_target_tracking_local_point", 
    "_target_tracking_mode", 
    "_target_tracking_part", 
    "_target_turret_enable", 
    "_target_turret_point", 
    "_turret_center", 
    "_validate_tracked_armor_point", 
    "_vehicle_local_to_world", 
    "_vehicle_position", 
    "_world_to_vehicle_local", 
    "absolute_import", 
    "aiming_point_reset_key", 
    "aiming_point_update", 
    "armor_scanning_grid_size", 
    "checking_target_availability", 
    "game", 
    "getMatinfo", 
    "get_target", 
    "get_target_armor_point", 
    "get_target_hull_point", 
    "get_target_id", 
    "get_target_point", 
    "get_target_turret_point", 
    "has_target", 
    "is_target_turret_available", 
    "math", 
    "maximum_projectile_angle_to_armor", 
    "start", 
    "stop", 
    "target_lock_button", 
    "target_max_distance", 
    "target_search_angle"
  ]
}

### gui.mods.mod_target_lock_v2_3.ARMOR_POINT_EPSILON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_target_lock_v2_3.MIN_INCIDENCE_COS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_target_lock_v2_3.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.mods.mod_target_lock_v2_3.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_target_lock_v2_3.TankPartIndexes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._acquire_target

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._battle_active

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_target_lock_v2_3._battle_callback_id

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_target_lock_v2_3._battle_tick

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Fast loop: RMB acquisition plus continuous tracking of a locked target.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._camera_center_ray

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Return normalized camera-center ray and its world origin.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._candidate_path_visible

- Kind: function
- Signature: (player, target, start, end)
- Evidence: RUNTIME_INTROSPECTION

Check static and dynamic obstructions when client APIs are available.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "player", 
      "target", 
      "start", 
      "end"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._choose_tracking_point

- Kind: function
- Signature: (player)
- Evidence: RUNTIME_INTROSPECTION

Run one tracking state machine: armor point first, hull center fallback.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._clear_target

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Drop the lock, clear point data, and restore normal aiming.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._clear_target_armor_data

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Clear armor-point world/local coordinates and part metadata.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._clear_target_hull_data

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Clear the independent hull-center coordinate.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._clear_target_turret_data

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Clear turret coordinates and disable probing for the current target.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._collision_is_part

- Kind: function
- Signature: (vehicle, part_id, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "part_id", 
      "part"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._compute_piercing_at_distance

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "piercingPower", 
      "dist", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:battle_modifiers_ext.battle_modifiers.BattleModifiers>"
    ], 
    "filename": "scripts/common/helpers_common.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._custom_shot_point_source

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_target_lock_v2_3._death_latched

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_target_lock_v2_3._find_best_armor_point

- Kind: function
- Signature: (player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Search hull first, then turret using the currently selected shell.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "player", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._find_target

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

On RMB only: validate arena/own tank/team, then search a live enemy.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._first_visible_penetrable_point

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Find the thinnest visible and penetrable point on one vehicle part.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "player", 
      "vehicle", 
      "part", 
      "muzzle", 
      "grid_size", 
      "piercing_profile"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._get_current_shell_piercing

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Return current-shell penetration at the requested distance.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "player", 
      "distance", 
      "piercing_profile"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._get_current_shell_piercing_profile

- Kind: function
- Signature: (player)
- Evidence: RUNTIME_INTROSPECTION

Read penetration data for the shell selected in the battle ammo UI.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._get_gun_rotator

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._get_muzzle_world_position

- Kind: function
- Signature: (player)
- Evidence: RUNTIME_INTROSPECTION

Estimate the current gun muzzle in world coordinates.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._get_player

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._get_vehicle_descriptor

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._hull_center

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Return the geometric center of the hull in world coordinates.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._input_class_hooked

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_target_lock_v2_3._install_class_input_hook

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._install_shot_point_source

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Keep the selected point hook installed on the active gun rotator.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._is_on_arena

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._is_own_tank_alive

- Kind: function
- Signature: (player=)
- Evidence: RUNTIME_INTROSPECTION

Micro-check: is the player's currently controlled tank alive?

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._is_target_alive

- Kind: function
- Signature: (target=, target_id=)
- Evidence: RUNTIME_INTROSPECTION

Micro-check target life state using arena status and live entity.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "target", 
      "target_id"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._is_vehicle_alive

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Return whether a vehicle entity exists, started, and is alive.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._lifecycle_callback_id

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_target_lock_v2_3._lifecycle_started

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_target_lock_v2_3._lifecycle_tick

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Wait for a new arena session and a living own tank.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._original_input_handle_key_event

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_target_lock_v2_3._original_shot_point_source

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_target_lock_v2_3._own_life_check_time

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_target_lock_v2_3._part_bbox_and_offset

- Kind: function
- Signature: (vehicle, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "part"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._poll_reset_key

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._poll_rmb

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1078, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._process_reset_key

- Kind: function
- Signature: (is_down, key, is_repeat)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "is_down", 
      "key", 
      "is_repeat"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1029, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._process_rmb

- Kind: function
- Signature: (is_down, key, is_repeat)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "is_down", 
      "key", 
      "is_repeat"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1064, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._read_flag

- Kind: function
- Signature: (obj, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "obj", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._refresh_target_coordinates

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Refresh independent hull/turret center coordinates.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._refresh_target_hull_coordinates

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Refresh hull-center coordinates independently; clear on failure.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._refresh_target_turret_coordinates

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Refresh turret-center coordinates on every update; clear on failure.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._reset_aiming_point

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Clear only the selected point; keep the currently locked vehicle.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._reset_key_event_seen

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_target_lock_v2_3._reset_key_was_down

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_target_lock_v2_3._restore_class_input_hook

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._restore_shot_point_source

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._rmb_event_seen

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_target_lock_v2_3._rmb_reset

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._rmb_was_down

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_target_lock_v2_3._rotator

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_target_lock_v2_3._schedule_battle_tick

- Kind: function
- Signature: (delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "delay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._schedule_lifecycle_tick

- Kind: function
- Signature: (delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "delay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._search_and_set_armor_point

- Kind: function
- Signature: (player)
- Evidence: RUNTIME_INTROSPECTION

Run a full hull-then-turret search and store the selected point.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._set_target

- Kind: function
- Signature: (vehicle, vehicle_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "vehicle_id"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._start_battle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Start input handling and target tracking for a living arena player.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._stop_battle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Stop battle work and release every hook and target-related value.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._target

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_target_lock_v2_3._target_armor_point

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_target_lock_v2_3._target_hull_point

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_target_lock_v2_3._target_id

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_target_lock_v2_3._target_last_armor_search

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_target_lock_v2_3._target_last_life_check

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_target_lock_v2_3._target_point

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_target_lock_v2_3._target_tracking_local_point

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_target_lock_v2_3._target_tracking_mode

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_target_lock_v2_3._target_tracking_part

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_target_lock_v2_3._target_turret_enable

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.mod_target_lock_v2_3._target_turret_point

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.mods.mod_target_lock_v2_3._turret_center

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Return the turret bounding-box center, or None when unavailable.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._validate_tracked_armor_point

- Kind: function
- Signature: (player)
- Evidence: RUNTIME_INTROSPECTION

Validate the one stored armor point and refresh its world position.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._vehicle_local_to_world

- Kind: function
- Signature: (vehicle, local_point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "local_point"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._vehicle_position

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3._world_to_vehicle_local

- Kind: function
- Signature: (vehicle, world_point)
- Evidence: RUNTIME_INTROSPECTION

Convert a world point to vehicle-local coordinates when supported.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "world_point"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3.aiming_point_reset_key

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_target_lock_v2_3.aiming_point_update

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_target_lock_v2_3.armor_scanning_grid_size

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_target_lock_v2_3.checking_target_availability

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_target_lock_v2_3.getMatinfo

- Kind: function
- Signature: (vehicleEntity, partIndex, matKind, isWheeledVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicleEntity", 
      "partIndex", 
      "matKind", 
      "isWheeledVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/vehicle_utils.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3.get_target

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3.get_target_armor_point

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Return the independently stored armor-point world coordinate.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3.get_target_hull_point

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3.get_target_id

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3.get_target_point

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Return the current selected world-space tracking point, or None.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3.get_target_turret_point

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3.has_target

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3.is_target_turret_available

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3.maximum_projectile_angle_to_armor

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_target_lock_v2_3.start

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Initialize once and wait for an arena with a living player vehicle.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3.stop

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Fully stop the mod, cancel callbacks, and restore original hooks.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/aimbot/mod_target_lock_v2_3.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.mods.mod_target_lock_v2_3.target_lock_button

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_target_lock_v2_3.target_max_distance

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_target_lock_v2_3.target_search_angle

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.mods.mod_target_lock_v2_3.TankPartIndexes — DECLARES_METHOD → gui.mods.mod_target_lock_v2_3.TankPartIndexes.getName (Runtime class dictionary)
- gui.mods.mod_target_lock_v2_3.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mods.mod_target_lock_v2_3 — IMPORTS → AvatarInputHandler (Runtime module namespace reference)
- gui.mods.mod_target_lock_v2_3 — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.mods.mod_target_lock_v2_3 — IMPORTS → Keys (Runtime module namespace reference)
- gui.mods.mod_target_lock_v2_3 — IMPORTS → Math (Runtime module namespace reference)
- gui.mods.mod_target_lock_v2_3 — IMPORTS → game (Runtime module namespace reference)
- gui.mods.mod_target_lock_v2_3 — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:01Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 8 relationships.
