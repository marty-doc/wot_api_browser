# gui.battle_control.controllers.vehicles_tracking.tracking_ctrl runtime API

- Module: gui.battle_control.controllers.vehicles_tracking.tracking_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:40Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "IVehicleMechanicTrackers", 
    "IVehicleTrackers", 
    "IVehiclesTrackingController", 
    "UNKNOWN_VEHICLE_ID", 
    "VehiclesTrackingController", 
    "_CURR_VEH_KEY", 
    "_TrackersCollection", 
    "_VehicleMechanicTrackers", 
    "_VehicleTrackers", 
    "absolute_import", 
    "createVehicleEntityTracker", 
    "createVehicleMechanicsTracker", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "startCurrentMechanicsTracking", 
    "startMechanicsTracking", 
    "stopCurrentMechanicsTracking", 
    "stopMechanicsTracking"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers.startCurrentMechanicsTracking

- Kind: method
- Signature: (self, mechanics, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanics", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers.startMechanicsTracking

- Kind: method
- Signature: (self, vehicleID, mechanics, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "mechanics", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers.stopCurrentMechanicsTracking

- Kind: method
- Signature: (self, mechanics, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanics", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers.stopMechanicsTracking

- Kind: method
- Signature: (self, vehicleID, mechanics, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "mechanics", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "startCurrentVehicleTracking", 
    "startVehicleTracking", 
    "stopCurrentVehicleTracking", 
    "stopVehicleTracking"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers.startCurrentVehicleTracking

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers.startVehicleTracking

- Kind: method
- Signature: (self, vehicleID, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers.stopCurrentVehicleTracking

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers.stopVehicleTracking

- Kind: method
- Signature: (self, vehicleID, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "vehicleMechanicTrackers", 
    "vehicleTrackers"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController.vehicleMechanicTrackers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController"
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController.vehicleTrackers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController"
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.UNKNOWN_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_VehiclesTrackingController__onVehiclePassengerUpdate", 
    "getControllerID", 
    "startControl", 
    "stopControl", 
    "vehicleMechanicTrackers", 
    "vehicleTrackers"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController._VehiclesTrackingController__onVehiclePassengerUpdate

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.vehicleMechanicTrackers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController"
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.vehicleTrackers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController"
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._CURR_VEH_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_addTracking", 
    "_removeTracking", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection._addTracking

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "listener", 
      "trackerKey", 
      "trackerFactory", 
      "trackerArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection._removeTracking

- Kind: method
- Signature: (self, listener, trackerKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "listener", 
      "trackerKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "startCurrentMechanicsTracking", 
    "startMechanicsTracking", 
    "stopCurrentMechanicsTracking", 
    "stopMechanicsTracking"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.startCurrentMechanicsTracking

- Kind: method
- Signature: (self, mechanics, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanics", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.startMechanicsTracking

- Kind: method
- Signature: (self, vehicleID, mechanics, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "mechanics", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.stopCurrentMechanicsTracking

- Kind: method
- Signature: (self, mechanics, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanics", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.stopMechanicsTracking

- Kind: method
- Signature: (self, vehicleID, mechanics, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "mechanics", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "destroy", 
    "startCurrentVehicleTracking", 
    "startVehicleTracking", 
    "stopCurrentVehicleTracking", 
    "stopVehicleTracking", 
    "updateCurrentVehicle"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.startCurrentVehicleTracking

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.startVehicleTracking

- Kind: method
- Signature: (self, vehicleID, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.stopCurrentVehicleTracking

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.stopVehicleTracking

- Kind: method
- Signature: (self, vehicleID, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.updateCurrentVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_ctrl.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.createVehicleEntityTracker

- Kind: function
- Signature: (vehicleID=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/__init__.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.createVehicleMechanicsTracker

- Kind: function
- Signature: (trackedMechanics)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "trackedMechanics"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/__init__.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.viewitems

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

### gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.viewvalues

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
    "first_line": 296, 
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

- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers.startCurrentMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers.startMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers.stopCurrentMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers.stopMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleMechanicTrackers — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers.startCurrentVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers.startVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers.stopCurrentVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers.stopVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehicleTrackers — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController.vehicleMechanicTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController.vehicleTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.IVehiclesTrackingController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController._VehiclesTrackingController__onVehiclePassengerUpdate (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.vehicleMechanicTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController.vehicleTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl.VehiclesTrackingController — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection._addTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection._removeTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection.destroy (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.destroy (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.startCurrentMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.startMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.stopCurrentMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers.stopMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleMechanicTrackers — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.destroy (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.startCurrentVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.startVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.stopCurrentVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.stopVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers.updateCurrentVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._TrackersCollection (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl._VehicleTrackers — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl — IMPORTS → typing (Runtime module namespace reference)
- gui.battle_control.controllers.vehicles_tracking.tracking_ctrl — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:40Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 42 relationships.
