# gui.Scaleform.daapi.view.battle.shared.crosshair.plugins runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.crosshair.plugins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:50Z
- Symbols: 612
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 158, 
  "attribute_names": [
    "AIM", 
    "AUTOLOADERBOOSTVIEWSTATES", 
    "AUTORELOADER_SURGE_STATE", 
    "AccuracyStacksPlugin", 
    "AimDamagePlugin", 
    "AimDistancePlugin", 
    "AmmoPlugin", 
    "ArtyCameraDistancePlugin", 
    "AutoReloadingBoostStates", 
    "AutoreloaderSurgePlugin", 
    "AuxiliaryRocketLauncherPlugin", 
    "BattleFuryPlugin", 
    "BattleReplay", 
    "BigWorld", 
    "CLIP_RELOADING_TYPES", 
    "CROSSHAIR_CONSTANTS", 
    "CROSSHAIR_VIEW_ID", 
    "CTRL_MODE_NAME", 
    "CameraTransitionPlugin", 
    "ChargePlugin", 
    "ChargeableBurstPlugin", 
    "ContainersListener", 
    "CorePlugin", 
    "CrosshairPlugin", 
    "CrosshairUpdatersPlugin", 
    "CurrentShellDamageUpdater", 
    "DUALGUN_CHARGER_STATUS", 
    "DUAL_GUN_MARKER_STATE", 
    "DevShotResultIndicatorPlugin", 
    "Dict", 
    "DualAccuracyGunPlugin", 
    "DualAccuracyUpdater", 
    "DualGunPlugin", 
    "DualGunSoundEvents", 
    "ENTITY_IN_FOCUS_TYPE", 
    "EVENT_BUS_SCOPE", 
    "EventBusPlugin", 
    "GAME", 
    "GRAPHICS", 
    "GUI_SETTINGS", 
    "GameEvent", 
    "GunMarkersInvalidatePlugin", 
    "IBattleSessionProvider", 
    "IDualAccuracyView", 
    "IMechanicPassengerView", 
    "IMechanicStatesListenerLogic", 
    "INGAME_GUI", 
    "IPlugin", 
    "IS_DEVELOPMENT", 
    "ISettingsCore", 
    "IShootingReactionsView", 
    "ITwinGunView", 
    "IVehicleTrackedMechanicsView", 
    "IntEnum", 
    "Iterable", 
    "List", 
    "LowChargeShotPlugin", 
    "LowChargeShotReloadingState", 
    "MS_IN_SECOND", 
    "MutableDamagePlugin", 
    "NET_TYPE_OVERRIDE", 
    "Optional", 
    "OverheatStacksPlugin", 
    "PluginsCollection", 
    "PropellantGunPlugin", 
    "PythonTimer", 
    "R", 
    "ReticlePillboxPlugin", 
    "SERVER_TICK_LENGTH", 
    "SHELL_QUANTITY_UNKNOWN", 
    "SHELL_SET_RESULT", 
    "SHOT_RESULT_TO_ALT_COLOR", 
    "SHOT_RESULT_TO_DEFAULT_COLOR", 
    "SPGAim", 
    "SPGShotIndicatorState", 
    "SPGShotResultData", 
    "SPGShotResultEnum", 
    "SPGShotResultIndicatorPlugin", 
    "STATIONARY_RELOAD_STATE", 
    "SettingsPlugin", 
    "ShellCalibrationPlugin", 
    "ShootingReactionsUpdater", 
    "ShotDonePlugin", 
    "ShotResultIndicatorPlugin", 
    "SiegeModePlugin", 
    "SoftException", 
    "SoundGroups", 
    "SpeedometerWheeledTech", 
    "StanceDancePlugin", 
    "StationaryReloadingPlugin", 
    "TYPE_CHECKING", 
    "TemperatureHeatingZonesPlugin", 
    "TimeInterval", 
    "TwinGunPlugin", 
    "TwinGunUpdater", 
    "Type", 
    "VEHICLE_MISC_STATUS", 
    "VEHICLE_VIEW_STATE", 
    "VehicleMechanicCrosshairPlugin", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "VehicleMechanicPassengerUpdater", 
    "VehicleMechanicStatesUpdater", 
    "VehicleMechanicsPlugin", 
    "VehicleStatePlugin", 
    "VehicleTrackedMechanicsUpdater", 
    "ViewUpdatersCollection", 
    "_ASAutoReloadProxy", 
    "_AmmoSettings", 
    "_CassetteSettings", 
    "_DEVICE_ENGINE_NAME", 
    "_DEVICE_REPAIRED", 
    "_DistancePlugin", 
    "_FET", 
    "_LISTENING_SETTINGS", 
    "_PythonAutoReloadProxy", 
    "_PythonAutoloaderBoostTicker", 
    "_PythonClipLoadingTicker", 
    "_PythonReloadTicker", 
    "_PythonShellInGunTicker", 
    "_PythonTicker", 
    "_ReloadingAnimationsProxy", 
    "_SETTINGS_KEYS", 
    "_SETTINGS_KEY_TO_VIEW_ID", 
    "_SETTINGS_VIEWS", 
    "_SIEGE_STATE", 
    "_TARGET_UPDATE_INTERVAL", 
    "_VIEW_CONSTANTS", 
    "_VIEW_ID_TO_SETTINGS_KEY", 
    "_createAmmoSettings", 
    "_logger", 
    "_makeSettingsVO", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "chooseSetting", 
    "computeDamageAtDist", 
    "createPlugins", 
    "crosshair_proxy", 
    "decimal_round", 
    "defaultdict", 
    "dependency", 
    "deque", 
    "division", 
    "eventHandler", 
    "g_eventBus", 
    "g_playerEvents", 
    "g_replayEvents", 
    "getHealthPercent", 
    "gun_marker_ctrl", 
    "hasVehicleDescrMechanic", 
    "logging", 
    "makeHtmlString", 
    "math", 
    "namedtuple", 
    "round_py2_style_int", 
    "takewhile", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AIM

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARCADE", 
    "ARMOR_FLASHLIGHT", 
    "CONTOUR", 
    "SNIPER", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AUTOLOADERBOOSTVIEWSTATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CHARGED", 
    "INVISIBLE", 
    "RECHARGE", 
    "WAITING_TO_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AUTORELOADER_SURGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CHARGING", 
    "IN_USE", 
    "MAX_CHARGES", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_AccuracyStacksPlugin__update", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin._AccuracyStacksPlugin__update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin._clearParentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_AGGREGATION_COUNT", 
    "_AGGREGATION_DELTA", 
    "_AimDamagePlugin__collectDamageEvent", 
    "_AimDamagePlugin__damageEvents", 
    "_AimDamagePlugin__gunInstallations", 
    "_AimDamagePlugin__hasDamageReferences", 
    "_AimDamagePlugin__highDamageReference", 
    "_AimDamagePlugin__invalidateAimDamage", 
    "_AimDamagePlugin__invalidateCurrentShell", 
    "_AimDamagePlugin__invalidateCurrentVehicle", 
    "_AimDamagePlugin__invalidateDamageReferences", 
    "_AimDamagePlugin__mediumDamageReference", 
    "_AimDamagePlugin__onVehicleFeedbackReceived", 
    "_AimDamagePlugin__shellDamage", 
    "_AimDamagePlugin__updateAimDamageStage", 
    "_AimDamagePlugin__vehicleDamageRate", 
    "_DAMAGE_EVENTS", 
    "_HIGH_DAMAGE_RATE", 
    "_MEDIUM_DAMAGE_RATE", 
    "_invalidateAimDamage", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__collectDamageEvent

- Kind: method
- Signature: (self, index, damage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "damage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__invalidateAimDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__invalidateCurrentShell

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__invalidateCurrentVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__invalidateDamageReferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, _, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "_", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__updateAimDamageStage

- Kind: method
- Signature: (self, damage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "damage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._invalidateAimDamage

- Kind: method
- Signature: (self, gunInstallationIndex, damage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunInstallationIndex", 
      "damage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_AimDistancePlugin__onVehicleFeedbackReceived", 
    "_AimDistancePlugin__startTrack", 
    "_AimDistancePlugin__stopTrack", 
    "_AimDistancePlugin__trackID", 
    "_onCrosshairViewChanged", 
    "_update", 
    "_updateGunMarkerDistance", 
    "_updateTargetDistance", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._AimDistancePlugin__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._AimDistancePlugin__startTrack

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._AimDistancePlugin__stopTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "immediate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._updateGunMarkerDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._updateTargetDistance

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "target"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_AmmoPlugin__autoReloadCallbackID", 
    "_AmmoPlugin__autoReloadFirstShellCallback", 
    "_AmmoPlugin__autoReloadSnapshot", 
    "_AmmoPlugin__burstSize", 
    "_AmmoPlugin__guiSettings", 
    "_AmmoPlugin__isGunAutoReloadTimerCritical", 
    "_AmmoPlugin__isGunAutoReloadTimerOn", 
    "_AmmoPlugin__isShowingAutoloadingBoost", 
    "_AmmoPlugin__notifyAutoLoader", 
    "_AmmoPlugin__onCurrentShellChanged", 
    "_AmmoPlugin__onCurrentShellReset", 
    "_AmmoPlugin__onGunAutoReloadBoostUpd", 
    "_AmmoPlugin__onGunAutoReloadTimeSet", 
    "_AmmoPlugin__onGunReloadCleared", 
    "_AmmoPlugin__onGunReloadTimeSet", 
    "_AmmoPlugin__onGunSettingsSet", 
    "_AmmoPlugin__onPredictedGunReloadTimeSet", 
    "_AmmoPlugin__onReplayPaused", 
    "_AmmoPlugin__onShellChangeTimeUpdated", 
    "_AmmoPlugin__onShellsUpdated", 
    "_AmmoPlugin__onVehicleControlling", 
    "_AmmoPlugin__reCalcFirstShellAutoReload", 
    "_AmmoPlugin__reloadAnimator", 
    "_AmmoPlugin__scaledInterval", 
    "_AmmoPlugin__setReloadingState", 
    "_AmmoPlugin__setup", 
    "_AmmoPlugin__setupGuiSettings", 
    "_AmmoPlugin__shellsInClip", 
    "fini", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__autoReloadFirstShellCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__isGunAutoReloadTimerCritical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__isGunAutoReloadTimerOn

- Kind: method
- Signature: (self, stationaryState, timeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stationaryState", 
      "timeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__notifyAutoLoader

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onCurrentShellChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onCurrentShellReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onGunAutoReloadBoostUpd

- Kind: method
- Signature: (self, state, stateDuration, stateTotalTime, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "state", 
      "stateDuration", 
      "stateTotalTime", 
      "extraData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onGunAutoReloadTimeSet

- Kind: method
- Signature: (self, timeState, stationaryState, stunned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "timeState", 
      "stationaryState", 
      "stunned"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onGunReloadCleared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onGunReloadTimeSet

- Kind: method
- Signature: (self, _, state, skipAutoLoader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "state", 
      "skipAutoLoader"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onGunSettingsSet

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunSettings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onPredictedGunReloadTimeSet

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onReplayPaused

- Kind: method
- Signature: (self, isPaused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPaused"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onShellChangeTimeUpdated

- Kind: method
- Signature: (self, isActive, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isActive", 
      "times"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onShellsUpdated

- Kind: method
- Signature: (self, _, quantity, quantityInClip, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "_", 
      "quantity", 
      "quantityInClip", 
      "result"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onVehicleControlling

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__reCalcFirstShellAutoReload

- Kind: method
- Signature: (self, baseTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "baseTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__setReloadingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__setup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctrl", 
      "isReplayPlaying"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__setupGuiSettings

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunSettings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ArtyCameraDistancePlugin__simpleUpdate", 
    "_ArtyCameraDistancePlugin__updateCameraDistance", 
    "_ArtyCameraDistancePlugin__updateWithAutoChangeMode", 
    "_MAX_VALUE", 
    "_MID_VALUE", 
    "_MIN_VALUE", 
    "_onCrosshairViewChanged", 
    "_update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin._ArtyCameraDistancePlugin__simpleUpdate

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrl"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin._ArtyCameraDistancePlugin__updateCameraDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1936, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin._ArtyCameraDistancePlugin__updateWithAutoChangeMode

- Kind: method
- Signature: (self, curCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "curCtrl"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin._onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1929, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoReloadingBoostStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CHARGED", 
    "CHARGING", 
    "INAPPLICABLE", 
    "NOT_ACTIVE", 
    "UNAVAILABLE", 
    "WAITING_FOR_START"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_AutoreloaderSurgePlugin__update", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin._AutoreloaderSurgePlugin__update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 3019, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin._clearParentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 3010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 3015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 3000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 3005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_AuxiliaryRocketLauncherPlugin__updateAimingMode", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin._AuxiliaryRocketLauncherPlugin__updateAimingMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isInAimingMode", 
      "force"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin._clearParentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin.onStateTransition

- Kind: method
- Signature: (self, _, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "newState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleFuryPlugin__update", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin._BattleFuryPlugin__update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin._clearParentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CLIP_RELOADING_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AUTO_LOADER_CLIP", 
    "CASSETTE_CLIP", 
    "CONTROLLABLE_RELOAD", 
    "EXTRA_SHOT_CLIP", 
    "HIDDEN", 
    "SHELL_CALIBRATION_CLIP", 
    "UNLIMITED_CLIP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CROSSHAIR_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ART_SHOT_INDICATOR_ACTIVE", 
    "ART_SHOT_INDICATOR_EMPTY_SHELL", 
    "ART_SHOT_INDICATOR_NOT_ACTIVE", 
    "CROSSHAIR_BLINK_GREEN_HORIZONTAL", 
    "CROSSHAIR_BLINK_INVISIBLE", 
    "INVISIBLE", 
    "NET_SEPARATOR_TYPE_DEFAULT", 
    "NET_SEPARATOR_TYPE_EMPTY", 
    "NET_SEPARATOR_TYPE_SHORT", 
    "VISIBLE_ALL", 
    "VISIBLE_AMMO_COUNT", 
    "VISIBLE_NET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CROSSHAIR_VIEW_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_CameraTransitionPlugin__onSniperCameraTransition", 
    "_TRANSITION_SOUNDS", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin._CameraTransitionPlugin__onSniperCameraTransition

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ChargePlugin__update", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin._ChargePlugin__update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin._clearParentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ChargeableBurstPlugin__invalidateChargeableBurstMode", 
    "_ChargeableBurstPlugin__invalidateState", 
    "_ChargeableBurstPlugin__onCurrentShellChanged", 
    "_ChargeableBurstPlugin__onCurrentShellReset", 
    "_ChargeableBurstPlugin__onShellsUpdated", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTransition", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._ChargeableBurstPlugin__invalidateChargeableBurstMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._ChargeableBurstPlugin__invalidateState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._ChargeableBurstPlugin__onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._ChargeableBurstPlugin__onCurrentShellReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._ChargeableBurstPlugin__onShellsUpdated

- Kind: method
- Signature: (self, intCD, quantity, quantityInClip, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCD", 
      "quantity", 
      "quantityInClip", 
      "result"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._clearParentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "events", 
      "raiseException"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_CorePlugin__onCrosshairPositionChanged", 
    "_CorePlugin__onCrosshairScaleChanged", 
    "_CorePlugin__onCrosshairSizeChanged", 
    "_CorePlugin__onCrosshairViewChanged", 
    "_CorePlugin__onCrosshairZoomFactorChanged", 
    "_CorePlugin__setup", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__onCrosshairPositionChanged

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__onCrosshairScaleChanged

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__onCrosshairSizeChanged

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__onCrosshairZoomFactorChanged

- Kind: method
- Signature: (self, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoomFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__setup

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrl"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_isHideAmmo", 
    "_playSound2D", 
    "sessionProvider", 
    "settingsCore"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin._isHideAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin._playSound2D

- Kind: method
- Signature: (self, soundID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CrosshairUpdatersPlugin__updatersCollection", 
    "_getViewUpdaters", 
    "fini", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CurrentShellDamageUpdater__getCurrentShellDamage", 
    "_CurrentShellDamageUpdater__onCurrentShellDamageChanged", 
    "_CurrentShellDamageUpdater__sessionProvider", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater._CurrentShellDamageUpdater__getCurrentShellDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/current_shell_damage_updater.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater._CurrentShellDamageUpdater__onCurrentShellDamageChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/current_shell_damage_updater.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/current_shell_damage_updater.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/current_shell_damage_updater.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DUALGUN_CHARGER_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "APPLIED", 
    "BEFORE_PREPARING", 
    "CANCELED", 
    "PREPARING", 
    "UNAVAILABLE"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DUAL_GUN_MARKER_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DIMMED", 
    "LEFT_PART_ACTIVE", 
    "RIGHT_PART_ACTIVE", 
    "VISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DevShotResultIndicatorPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getShotResult"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DevShotResultIndicatorPlugin._getShotResult

- Kind: method
- Signature: (self, gunMarkerState, supportMarkersInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DevShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunMarkerState", 
      "supportMarkersInfo"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_clearParentState", 
    "_getViewUpdaters", 
    "setDualAccuracyState"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.IDualAccuracyView"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin._clearParentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin.setDualAccuracyState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DualAccuracyUpdater__onSetDualAccState", 
    "destroy", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater._DualAccuracyUpdater__onSetDualAccState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/dual_accuracy_updater.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/dual_accuracy_updater.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/dual_accuracy_updater.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/dual_accuracy_updater.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_DualGunPlugin__getChargeMarkerState", 
    "_DualGunPlugin__isDualGunVehicle", 
    "_DualGunPlugin__onCrosshairViewChanged", 
    "_DualGunPlugin__onMultiGunCollisionsUpdated", 
    "_DualGunPlugin__onVehicleControlling", 
    "_DualGunPlugin__onVehicleStateUpdated", 
    "_DualGunPlugin__updateDualGunChargeState", 
    "_DualGunPlugin__updateDualGunMarkerState", 
    "_DualGunPlugin__updateSiegeState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__getChargeMarkerState

- Kind: method
- Signature: (self, viewID, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewID", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__onMultiGunCollisionsUpdated

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__onVehicleStateUpdated

- Kind: method
- Signature: (self, stateID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__updateDualGunChargeState

- Kind: method
- Signature: (self, state, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "time"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__updateDualGunMarkerState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewID", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__updateSiegeState

- Kind: method
- Signature: (self, siegeState, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "siegeState", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunSoundEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CHARGE_CANCEL", 
    "CHARGE_FAILED", 
    "CHARGE_FX", 
    "CHARGE_PRE", 
    "CHARGE_PROGRESS_STOP", 
    "CHARGE_SOUND_FX_LENGTH", 
    "CHARGE_STARTED", 
    "COOLDOWN_END", 
    "DAULGUN_RELOAD_SNIPER_SWITCH", 
    "NOT_ENOUGH_SHELLS", 
    "RTPC_CHARGE_PROGRESS", 
    "WEAPON_CHANGED", 
    "WEAPON_CHANGED_SOUND_LENGTH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ENTITY_IN_FOCUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DESTRUCTIBLE_ENTITY", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "InvisibleFlags", 
    "_EventBusPlugin__handleCrosshairView", 
    "_EventBusPlugin__handleCrosshairVisibility", 
    "_EventBusPlugin__handleGUIVisibility", 
    "_EventBusPlugin__setInvisibleFlag", 
    "_EventBusPlugin__state", 
    "_EventBusPlugin__updateVisibility", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin._EventBusPlugin__handleCrosshairView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin._EventBusPlugin__handleCrosshairVisibility

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin._EventBusPlugin__handleGUIVisibility

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin._EventBusPlugin__setInvisibleFlag

- Kind: method
- Signature: (self, value, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "flag"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin._EventBusPlugin__updateVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "BORDERLESS_SIZE", 
    "BRIGHTNESS_CORRECTION", 
    "COLOR_BLIND", 
    "COLOR_FILTER_IMAGES", 
    "COLOR_FILTER_INTENSITY", 
    "COLOR_FILTER_SETTING", 
    "COLOR_GRADING_TECHNIQUE", 
    "CONTRAST_CORRECTION", 
    "CUSTOM_AA_MODE", 
    "DECOR_LEVEL", 
    "DRR_AUTOSCALER_ENABLED", 
    "DYNAMIC_FOV_ENABLED", 
    "DYNAMIC_RENDERER", 
    "EFFECTS_QUALITY", 
    "FAR_PLANE", 
    "FLORA_QUALITY", 
    "FOV", 
    "GAMMA_SETTING", 
    "GRAPHICS_QUALITY_HD_SD", 
    "GRAPHICS_QUALITY_HD_SD_HIGH", 
    "GRAPHICS_SETTINGS_LIST", 
    "HAVOK_ENABLED", 
    "HAVOK_QUALITY", 
    "IGB_HARDWARE_ACCELERATION", 
    "INCREASE_EFFECTS_CONTRAST_ENABLED", 
    "INTERFACE_SCALE", 
    "IS_SD_QUALITY", 
    "LIGHTING_QUALITY", 
    "MONITOR", 
    "MOTION_BLUR_QUALITY", 
    "MSAA_QUALITY", 
    "NATIVE_RESOLUTION", 
    "OBJECT_LOD", 
    "POST_PROCESSING_QUALITY", 
    "PRESETS", 
    "QUALITY_PRESET", 
    "REFRESH_RATE", 
    "RENDER_PIPELINE", 
    "RENDER_PIPELINE_QUALITY", 
    "RESOLUTION", 
    "SATURATION_CORRECTON", 
    "SEMITRANSPARENT_LEAVES_ENABLED", 
    "SHADER_DEBUG", 
    "SHADOWS_QUALITY", 
    "SHOW_PREBATTLE_HIGHLIGHTS", 
    "SNIPER_MODE_EFFECTS_QUALITY", 
    "SNIPER_MODE_GRASS_ENABLED", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_MODE_TERRAIN_TESSELLATION_ENABLED", 
    "SPEEDTREE_QUALITY", 
    "TERRAIN_QUALITY", 
    "TERRAIN_TESSELLATION_ENABLED", 
    "TESSELLATION_SUPPORTED", 
    "TEXTURE_QUALITY", 
    "TRACK_PHYSICS_QUALITY", 
    "TRIPLE_BUFFERED", 
    "VEHICLE_DUST_ENABLED", 
    "VEHICLE_TRACES_ENABLED", 
    "VERTICAL_SYNC", 
    "VIDEO_MODE", 
    "VISIBILITY_TUNNEL", 
    "WATER_QUALITY", 
    "WINDOW_MODE", 
    "WINDOW_SIZE", 
    "getColorSettings", 
    "getCustomColorSettings", 
    "getScreenConstants", 
    "presets"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GameEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_GunMarkersInvalidatePlugin__getVehicleInfo", 
    "_GunMarkersInvalidatePlugin__onGunMarkersSetChanged", 
    "_GunMarkersInvalidatePlugin__onGunSettingsSet", 
    "_GunMarkersInvalidatePlugin__onVehicleControlling", 
    "_GunMarkersInvalidatePlugin__setup", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin._GunMarkersInvalidatePlugin__getVehicleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin._GunMarkersInvalidatePlugin__onGunMarkersSetChanged

- Kind: method
- Signature: (self, markersInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markersInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin._GunMarkersInvalidatePlugin__onGunSettingsSet

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin._GunMarkersInvalidatePlugin__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin._GunMarkersInvalidatePlugin__setup

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrl"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IDualAccuracyView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setDualAccuracyState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IDualAccuracyView.setDualAccuracyState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IDualAccuracyView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/dual_accuracy_updater.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicPassengerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setVisibleForPassenger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicPassengerView.setVisibleForPassenger

- Kind: method
- Signature: (self, visibleForPassenger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicPassengerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visibleForPassenger"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_passenger_updater.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1091, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZE

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.chat_example

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.chat_shortcuts

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.efficiencyribbons

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.getRewardWindowBtnLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.getRewardWindowDescText

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.getRewardWindowHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.getRewardWindowSubHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.siegeModeHint

- Kind: method
- Signature: (cls, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_parentObj", 
    "fini", 
    "init", 
    "parentObj", 
    "reset", 
    "setAllMarkersActive", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.init

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.parentObj

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.setAllMarkersActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IShootingReactionsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onDiscreteShotsDone"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IShootingReactionsView.onDiscreteShotsDone

- Kind: method
- Signature: (self, gunInstallationSlot, isCurrentVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IShootingReactionsView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunInstallationSlot", 
      "isCurrentVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/shooting_updaters.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ITwinGunView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setDoubleBarrelMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ITwinGunView.setDoubleBarrelMode

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ITwinGunView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/twin_gun_updater.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IVehicleTrackedMechanicsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onTrackedMechanicsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IVehicleTrackedMechanicsView.onTrackedMechanicsUpdate

- Kind: method
- Signature: (self, mechanics)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IVehicleTrackedMechanicsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanics"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/tracked_mechanics_updater.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Iterable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Iterable", 
    "typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LowChargeShotPlugin__invalidateState", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin._LowChargeShotPlugin__invalidateState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin._clearParentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotReloadingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALMOST_FINISHED", 
    "EMPTY", 
    "FULL_CHARGE", 
    "INITIAL_RELOAD", 
    "LOW_CHARGE", 
    "NONE", 
    "QUICK_RELOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MS_IN_SECOND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_MutableDamagePlugin__invalidateCurrentShell", 
    "_MutableDamagePlugin__isShotWithMutableDamage", 
    "_MutableDamagePlugin__onVehicleFeedbackReceived", 
    "_MutableDamagePlugin__shellDescr", 
    "_MutableDamagePlugin__startTrack", 
    "_MutableDamagePlugin__stopTrack", 
    "_MutableDamagePlugin__targetID", 
    "_MutableDamagePlugin__updateDamage", 
    "_onCrosshairViewChanged", 
    "_update", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__invalidateCurrentShell

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2207, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__isShotWithMutableDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__startTrack

- Kind: method
- Signature: (self, vehicleID, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "target"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__stopTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "immediate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__updateDamage

- Kind: method
- Signature: (self, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "target"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.NET_TYPE_OVERRIDE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AUXILIARY_ROCKET_LAUNCHER", 
    "DISABLED", 
    "PILLBOX_MODE", 
    "SIEGE_MODE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_clearParentState", 
    "_getViewUpdaters", 
    "setVisibleForPassenger"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin._clearParentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin.setVisibleForPassenger

- Kind: method
- Signature: (self, visibleForPassenger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visibleForPassenger"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PluginsCollection__initArgs", 
    "_PluginsCollection__parentObjRef", 
    "_PluginsCollection__plugins", 
    "_invoke", 
    "addPlugins", 
    "fini", 
    "getPlugin", 
    "init", 
    "removePlugins", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection._invoke

- Kind: method
- Signature: (self, method, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.addPlugins

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "plugins", 
      "autoStart"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.getPlugin

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.init

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.removePlugins

- Kind: method
- Signature: (self, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/plugins.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_PropellantGunPlugin__invalidateState", 
    "_PropellantGunPlugin__updateView", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onCurrentShellDamageChanged", 
    "onStateObservation", 
    "onStatePrepared", 
    "setVisibleForPassenger"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin._PropellantGunPlugin__invalidateState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin._PropellantGunPlugin__updateView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin._clearParentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin.onCurrentShellDamageChanged

- Kind: method
- Signature: (self, newDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newDamage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin.setVisibleForPassenger

- Kind: method
- Signature: (self, visibleForPassenger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visibleForPassenger"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_setViewSnapshot", 
    "_startTick", 
    "_stopTick", 
    "_tick", 
    "_timeInterval", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer._setViewSnapshot

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer._startTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer._stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer._tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_common.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ReticlePillboxPlugin__getNetVisibleMask", 
    "_ReticlePillboxPlugin__getPillboxSiegeNetType", 
    "_ReticlePillboxPlugin__invalidateState", 
    "_ReticlePillboxPlugin__updateView", 
    "_getViewUpdaters", 
    "onStatePrepared", 
    "onStateTransition", 
    "setVisibleForPassenger"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin._ReticlePillboxPlugin__getNetVisibleMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin._ReticlePillboxPlugin__getPillboxSiegeNetType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin._ReticlePillboxPlugin__invalidateState

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin._ReticlePillboxPlugin__updateView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin.onStateTransition

- Kind: method
- Signature: (self, _, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "newState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin.setVisibleForPassenger

- Kind: method
- Signature: (self, visibleForPassenger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visibleForPassenger"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SHELL_QUANTITY_UNKNOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SHELL_SET_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ADDED", 
    "CASSETTE_RELOAD", 
    "CURRENT", 
    "UNDEFINED", 
    "UPDATED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGAim

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AIM_ENTRANCE_MODE", 
    "AUTO_CHANGE_AIM_MODE", 
    "SHOTS_RESULT_INDICATOR", 
    "SPG_SCALE_WIDGET", 
    "SPG_STRATEGIC_CAM_MODE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotIndicatorState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "ACTIVE_EMPTY_SHELL", 
    "EMPTY_SHELL", 
    "NOT_ACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ArtyShotResultVO(shotIdx, shellTypeName, shotResult, state)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "shellTypeName", 
    "shotIdx", 
    "shotResult", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ArtyShotResultVO object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ArtyShotResultVO object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData.shellTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData.shotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData.shotResult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIT", 
    "NOT_HIT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SPGShotResultIndicatorPlugin__cache", 
    "_SPGShotResultIndicatorPlugin__clear", 
    "_SPGShotResultIndicatorPlugin__currentFlyTimes", 
    "_SPGShotResultIndicatorPlugin__flyTimeIsActive", 
    "_SPGShotResultIndicatorPlugin__getState", 
    "_SPGShotResultIndicatorPlugin__isEnabled", 
    "_SPGShotResultIndicatorPlugin__onCrosshairViewChanged", 
    "_SPGShotResultIndicatorPlugin__onCurrentShellChanged", 
    "_SPGShotResultIndicatorPlugin__onSPGShotsIndicatorStateChanged", 
    "_SPGShotResultIndicatorPlugin__onSettingsChanged", 
    "_SPGShotResultIndicatorPlugin__onShellsUpdated", 
    "_SPGShotResultIndicatorPlugin__roundTime", 
    "_SPGShotResultIndicatorPlugin__setEnabled", 
    "_SPGShotResultIndicatorPlugin__updateUIIndicators", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__flyTimeIsActive

- Kind: method
- Signature: (self, shotResult, shellState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shotResult", 
      "shellState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicleDescriptor", 
      "shotIdx", 
      "shotIntCD", 
      "currentShell"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2039, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2036, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onCurrentShellChanged

- Kind: method
- Signature: (self, currentIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentIntCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onSPGShotsIndicatorStateChanged

- Kind: method
- Signature: (self, shotStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotStates"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onShellsUpdated

- Kind: method
- Signature: (self, *args, **_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2067, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__roundTime

- Kind: method
- Signature: (self, flyTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flyTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__setEnabled

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__updateUIIndicators

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.STATIONARY_RELOAD_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FINISHING", 
    "FIXING_GUN", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "TO_RELOADING_STATES", 
    "TRANSITION_STATES", 
    "toString"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.STATIONARY_RELOAD_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.STATIONARY_RELOAD_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SettingsPlugin__onSettingsChanged", 
    "_getSettings", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin._SettingsPlugin__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin._getSettings

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ShellCalibrationPlugin__invalidateState", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin._ShellCalibrationPlugin__invalidateState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2984, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin._clearParentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2978, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ShootingReactionsUpdater__onDiscreteShotsDone", 
    "_ShootingReactionsUpdater__sessionProvider", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater", 
    "gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater._ShootingReactionsUpdater__onDiscreteShotsDone

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/shooting_updaters.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/shooting_updaters.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getViewUpdaters", 
    "onDiscreteShotsDone"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin", 
    "gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin.onDiscreteShotsDone

- Kind: method
- Signature: (self, gunInstallationSlot, isCurrentVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunInstallationSlot", 
      "isCurrentVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_ShotResultIndicatorPlugin__cache", 
    "_ShotResultIndicatorPlugin__colors", 
    "_ShotResultIndicatorPlugin__isEnabled", 
    "_ShotResultIndicatorPlugin__mapping", 
    "_ShotResultIndicatorPlugin__onCrosshairViewChanged", 
    "_ShotResultIndicatorPlugin__onGunMarkerStateChanged", 
    "_ShotResultIndicatorPlugin__onSettingsChanged", 
    "_ShotResultIndicatorPlugin__onTeamChanged", 
    "_ShotResultIndicatorPlugin__onVehicleFeedbackReceived", 
    "_ShotResultIndicatorPlugin__piercingMultiplier", 
    "_ShotResultIndicatorPlugin__playerTeam", 
    "_ShotResultIndicatorPlugin__setColors", 
    "_ShotResultIndicatorPlugin__setEnabled", 
    "_ShotResultIndicatorPlugin__setMapping", 
    "_ShotResultIndicatorPlugin__shotResultResolver", 
    "_getSettings", 
    "_getShotResolverResult", 
    "_getShotResult", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__onGunMarkerStateChanged

- Kind: method
- Signature: (self, markerType, gunMarkerState, supportMarkersInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "markerType", 
      "gunMarkerState", 
      "supportMarkersInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__onTeamChanged

- Kind: method
- Signature: (self, teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, _, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "_", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__setColors

- Kind: method
- Signature: (self, isColorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isColorBlind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__setEnabled

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__setMapping

- Kind: method
- Signature: (self, keys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keys"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._getSettings

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._getShotResolverResult

- Kind: method
- Signature: (self, gunMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunMarker"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._getShotResult

- Kind: method
- Signature: (self, gunMarkerState, supportMarkersInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunMarkerState", 
      "supportMarkersInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SiegeModePlugin__getNetSeparatorOverride", 
    "_SiegeModePlugin__getSiegeEnabledNetOverride", 
    "_SiegeModePlugin__getStaticNetOverride", 
    "_SiegeModePlugin__hasStaticNetOverride", 
    "_SiegeModePlugin__onVehicleControlling", 
    "_SiegeModePlugin__onVehicleStateUpdated", 
    "_SiegeModePlugin__siegeState", 
    "_SiegeModePlugin__updateView", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__getNetSeparatorOverride

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__getSiegeEnabledNetOverride

- Kind: method
- Signature: (self, vTypeDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vTypeDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__getStaticNetOverride

- Kind: method
- Signature: (self, vTypeDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vTypeDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__hasStaticNetOverride

- Kind: method
- Signature: (self, vTypeDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vTypeDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__onVehicleStateUpdated

- Kind: method
- Signature: (self, stateID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__updateView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_SpeedometerWheeledTech__addSpedometer", 
    "_SpeedometerWheeledTech__burnoutLevelMax", 
    "_SpeedometerWheeledTech__burnoutWarningOn", 
    "_SpeedometerWheeledTech__cachedBurnoutLevel", 
    "_SpeedometerWheeledTech__changeBurnoutLevel", 
    "_SpeedometerWheeledTech__changeSpeedoType", 
    "_SpeedometerWheeledTech__destroyTimerShown", 
    "_SpeedometerWheeledTech__destroyTimersListener", 
    "_SpeedometerWheeledTech__getMaxSpeeds", 
    "_SpeedometerWheeledTech__onCrosshairViewChanged", 
    "_SpeedometerWheeledTech__onReplayTimeWarpStart", 
    "_SpeedometerWheeledTech__onSettingsChanged", 
    "_SpeedometerWheeledTech__onSpectatorModeChanged", 
    "_SpeedometerWheeledTech__onVehicleControlling", 
    "_SpeedometerWheeledTech__onVehicleStateUpdated", 
    "_SpeedometerWheeledTech__resetSpeedometer", 
    "_SpeedometerWheeledTech__setEngineDamageWarning", 
    "_SpeedometerWheeledTech__siegeState", 
    "_SpeedometerWheeledTech__stopEngineDamageWarning", 
    "_SpeedometerWheeledTech__updateBurnoutWarning", 
    "_SpeedometerWheeledTech__updateCurStateSpeedMode", 
    "_SpeedometerWheeledTech__updateCurrentBurnoutLevel", 
    "_SpeedometerWheeledTech__viewID", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__addSpedometer

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__changeBurnoutLevel

- Kind: method
- Signature: (self, burnoutLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "burnoutLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__changeSpeedoType

- Kind: method
- Signature: (self, siegeState, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "siegeState", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__destroyTimersListener

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__getMaxSpeeds

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onReplayTimeWarpStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onSpectatorModeChanged

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onVehicleStateUpdated

- Kind: method
- Signature: (self, stateID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__resetSpeedometer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__setEngineDamageWarning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__stopEngineDamageWarning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__updateBurnoutWarning

- Kind: method
- Signature: (self, vStateCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vStateCtrl"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__updateCurStateSpeedMode

- Kind: method
- Signature: (self, vStateCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vStateCtrl"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__updateCurrentBurnoutLevel

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_StanceDancePlugin__update", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin._StanceDancePlugin__update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin._clearParentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_StationaryReloadingPlugin__update", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStateObservation"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin._StationaryReloadingPlugin__update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin._clearParentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2795, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_TemperatureHeatingZonesPlugin__invalidateState", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin._TemperatureHeatingZonesPlugin__invalidateState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin._clearParentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin.onStateTransition

- Kind: method
- Signature: (self, _, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "newState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_TimeInterval__callbackID", 
    "_TimeInterval__interval", 
    "_TimeInterval__invoke", 
    "_TimeInterval__name", 
    "_TimeInterval__obj", 
    "isStarted", 
    "restart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval._TimeInterval__invoke

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval.restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_TwinGunPlugin__getTwinGunMarkerState", 
    "_TwinGunPlugin__isAliveEnemyInFocus", 
    "_TwinGunPlugin__onMultiGunCollisionsUpdated", 
    "_TwinGunPlugin__onVehicleFeedbackReceived", 
    "_TwinGunPlugin__updateTwinGunMarkerState", 
    "_UNDEFINED_TARGET_ID", 
    "_clearParentState", 
    "_getViewUpdaters", 
    "setDoubleBarrelMode", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
    "gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.ITwinGunView"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__getTwinGunMarkerState

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__isAliveEnemyInFocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__onMultiGunCollisionsUpdated

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, entityID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "entityID", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__updateTwinGunMarkerState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._clearParentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._getViewUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin.setDoubleBarrelMode

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TwinGunUpdater__onActiveGunsUpdate", 
    "destroy", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater._TwinGunUpdater__onActiveGunsUpdate

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/twin_gun_updater.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/twin_gun_updater.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/twin_gun_updater.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/twin_gun_updater.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VEHICLE_MISC_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "DESTROYED_DEVICE_IS_REPAIRING", 
    "DUALGUN_CHARGER_STATE", 
    "IN_DEATH_ZONE", 
    "IS_OBSERVED_BY_ENEMY", 
    "OTHER_VEHICLE_DAMAGED_DEVICES_VISIBLE", 
    "SIEGE_MODE_STATE_CHANGED", 
    "VEHICLE_DROWN_WARNING", 
    "VEHICLE_IS_OVERTURNED", 
    "_NOT_USED"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_clearParentState", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin", 
    "events_containers.common.containers.listener.ContainersListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin._clearParentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 2377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicKey"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleMechanicPassengerUpdater__getVisibleByPassenger", 
    "_VehicleMechanicPassengerUpdater__onVehiclePassengerUpdate", 
    "_VehicleMechanicPassengerUpdater__updateMechanicView", 
    "finalize", 
    "initialize", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater", 
    "gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__getVisibleByPassenger

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__onVehiclePassengerUpdate

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_passenger_updater.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__updateMechanicView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_passenger_updater.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_passenger_updater.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_passenger_updater.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_passenger_updater.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_passenger_updater.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_states_updater.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_states_updater.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_VEHICLE_MECHANIC_PLUGINS_MAP", 
    "_VehicleMechanicsPlugin__addTrackedMechanics", 
    "_VehicleMechanicsPlugin__removeTrackedMechanics", 
    "_VehicleMechanicsPlugin__sessionProvider", 
    "_isPluginEnabled", 
    "fini", 
    "onTrackedMechanicsUpdate", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.shared.utils.plugins.PluginsCollection", 
    "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin._VehicleMechanicsPlugin__addTrackedMechanics

- Kind: method
- Signature: (self, mechanics)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanics"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 3081, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin._VehicleMechanicsPlugin__removeTrackedMechanics

- Kind: method
- Signature: (self, mechanics)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanics"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 3092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin._isPluginEnabled

- Kind: method
- Signature: (self, mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanic"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 3069, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 3065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin.onTrackedMechanicsUpdate

- Kind: method
- Signature: (self, mechanics)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanics"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 3073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 3055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 3059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_VehicleStatePlugin__healthPercent", 
    "_VehicleStatePlugin__isPlayerVehicle", 
    "_VehicleStatePlugin__maxHealth", 
    "_VehicleStatePlugin__onGunReloadBoost", 
    "_VehicleStatePlugin__onPostMortemSwitched", 
    "_VehicleStatePlugin__onVehicleControlling", 
    "_VehicleStatePlugin__onVehicleFeedbackReceived", 
    "_VehicleStatePlugin__playerInfo", 
    "_VehicleStatePlugin__setHealth", 
    "_VehicleStatePlugin__setPlayerInfo", 
    "_VehicleStatePlugin__updateVehicleInfo", 
    "_onVehicleStateUpdated", 
    "_setMaxHealth", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onGunReloadBoost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1084, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, _, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "_", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__setHealth

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "health"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1028, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__setPlayerInfo

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__updateVehicleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._setMaxHealth

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "finalize", 
    "initialize", 
    "onMechanicComponentsUpdate"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater", 
    "events_containers.common.containers.listener.ContainersListener", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/tracked_mechanics_updater.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/tracked_mechanics_updater.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater.onMechanicComponentsUpdate

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/tracked_mechanics_updater.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "destroy", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/updaters_common.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/updaters_common.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection.initialize

- Kind: method
- Signature: (self, updaters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updaters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/updaters_common.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "hideAutoLoadingBoost", 
    "setClipAutoLoading", 
    "setReloading", 
    "setShellLoading", 
    "showAutoLoadingBoost"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy.hideAutoLoadingBoost

- Kind: method
- Signature: (self, showAnimation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showAnimation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy.setClipAutoLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "baseTime", 
      "isCritical", 
      "isTimerOn", 
      "isRedText"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy.setReloading

- Kind: method
- Signature: (self, state, isShotAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isShotAvailable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy.setShellLoading

- Kind: method
- Signature: (self, actualTime, baseTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actualTime", 
      "baseTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy.showAutoLoadingBoost

- Kind: method
- Signature: (self, timeLeft, stateTotalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "stateTotalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_AmmoSettings__sessionProvider", 
    "getBurstSize", 
    "getClipCapacity", 
    "getClipInterval", 
    "getState", 
    "hasAutoReload", 
    "hasAutoShoot", 
    "hasControllableReload", 
    "hasExtraShot", 
    "hasShellCalibration", 
    "isUnlimitedClip", 
    "reloadingType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.getBurstSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.getClipCapacity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.getClipInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.getState

- Kind: method
- Signature: (self, quantity, quantityInClip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "quantity", 
      "quantityInClip"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasAutoReload

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasAutoShoot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasControllableReload

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasExtraShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasShellCalibration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.isUnlimitedClip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.reloadingType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._CassetteSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getState"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._CassetteSettings.getState

- Kind: method
- Signature: (self, quantity, quantityInClip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._CassetteSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "quantity", 
      "quantityInClip"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DEVICE_ENGINE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DEVICE_REPAIRED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_distance", 
    "_interval", 
    "_onCrosshairViewChanged", 
    "_update", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin._onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._FET

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "hideAutoLoadingBoost", 
    "setClipAutoLoading", 
    "setReloading", 
    "setShellLoading", 
    "showAutoLoadingBoost"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy.hideAutoLoadingBoost

- Kind: method
- Signature: (self, showAnimation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showAnimation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy.setClipAutoLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "baseTime", 
      "isCritical", 
      "isTimerOn", 
      "isRedText"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy.setReloading

- Kind: method
- Signature: (self, state, isShotAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isShotAvailable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy.setShellLoading

- Kind: method
- Signature: (self, actualTime, baseTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actualTime", 
      "baseTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy.showAutoLoadingBoost

- Kind: method
- Signature: (self, timeLeft, stateTotalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "stateTotalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_setViewSnapshot", 
    "_stopTick", 
    "hideAnimation"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker._setViewSnapshot

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker._stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker.hideAnimation

- Kind: method
- Signature: (self, withAnimation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withAnimation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_setViewSnapshot", 
    "_stopTick", 
    "setCritical", 
    "setShowTimer", 
    "setTimerRed"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker._setViewSnapshot

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker._stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker.setCritical

- Kind: method
- Signature: (self, isCritical)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCritical"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker.setShowTimer

- Kind: method
- Signature: (self, showTimer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showTimer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker.setTimerRed

- Kind: method
- Signature: (self, isTimerRed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTimerRed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_PythonReloadTicker__getProgressInPercents", 
    "_setViewSnapshot", 
    "_stopTick", 
    "setReloadingBlocked", 
    "setShotAvailable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker._PythonReloadTicker__getProgressInPercents

- Kind: method
- Signature: (timeLeft, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "timeLeft", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker._setViewSnapshot

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker._stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker.setReloadingBlocked

- Kind: method
- Signature: (self, actualTime, baseTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actualTime", 
      "baseTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker.setShotAvailable

- Kind: method
- Signature: (self, isShotAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isShotAvailable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonShellInGunTicker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_setViewSnapshot", 
    "_stopTick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonShellInGunTicker._setViewSnapshot

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonShellInGunTicker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonShellInGunTicker._stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonShellInGunTicker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_hideView", 
    "_setViewSnapshot", 
    "_showView", 
    "startAnimation"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker._hideView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker._setViewSnapshot

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker._showView

- Kind: method
- Signature: (self, isBubble)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBubble"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker.startAnimation

- Kind: method
- Signature: (self, actualTime, baseTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actualTime", 
      "baseTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "hideAutoLoadingBoost", 
    "setClipAutoLoading", 
    "setReloading", 
    "setShellLoading", 
    "showAutoLoadingBoost"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.hideAutoLoadingBoost

- Kind: method
- Signature: (self, showAnimation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showAnimation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.setClipAutoLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "baseTime", 
      "isCritical", 
      "isTimerOn", 
      "isRedText"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.setReloading

- Kind: method
- Signature: (self, state, isShotAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isShotAvailable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.setShellLoading

- Kind: method
- Signature: (self, actualTime, baseTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actualTime", 
      "baseTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.showAutoLoadingBoost

- Kind: method
- Signature: (self, timeLeft, stateTotalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "stateTotalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._TARGET_UPDATE_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._VIEW_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "ACCURACY_GUN_ARCADE_MARKER_NAME", 
    "ACCURACY_GUN_MARKER_DEBUG_LINKAGE", 
    "ACCURACY_GUN_MARKER_LINKAGE", 
    "ACCURACY_GUN_SNIPER_MARKER_NAME", 
    "AIM_DAMAGE_STAGE_0", 
    "AIM_DAMAGE_STAGE_1", 
    "AIM_DAMAGE_STAGE_2", 
    "ARCADE_DUAL_ACC_GUN_MARKER_NAME", 
    "ARCADE_GUN_MARKER_NAME", 
    "ARTY_HIT_MARKER_LINKAGE", 
    "ARTY_HIT_MARKER_NAME", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_ARCADE_MARKER_NAME", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_MARKER_ARCADE_DEBUG_LINKAGE", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_MARKER_ARCADE_LINKAGE", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_MARKER_SNIPER_DEBUG_LINKAGE", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_MARKER_SNIPER_LINKAGE", 
    "AUXILIARY_ROCKET_LAUNCHER_GUN_SNIPER_MARKER_NAME", 
    "CHARGE_GUN_ARCADE_MARKER_NAME", 
    "CHARGE_GUN_MARKER_DEBUG_LINKAGE", 
    "CHARGE_GUN_MARKER_LINKAGE", 
    "CHARGE_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_ACCURACY_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_ACCURACY_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_ARCADE_GUN_MARKER_NAME", 
    "DEBUG_AUXILIARY_ROCKET_LAUNCHER_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_AUXILIARY_ROCKET_LAUNCHER_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_CHARGE_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_CHARGE_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_DUAL_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_DUAL_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_LOW_CHARGE_SHOT_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_LOW_CHARGE_SHOT_GUN_SNIPER_MARKER_NAME", 
    "DEBUG_SNIPER_GUN_MARKER_NAME", 
    "DEBUG_SPG_GUN_MARKER_NAME", 
    "DEBUG_TWIN_GUN_ARCADE_MARKER_NAME", 
    "DEBUG_TWIN_GUN_SNIPER_MARKER_NAME", 
    "DISPERSION_CIRCLE_RELOADING_TYPES", 
    "DUAL_GUN_ARCADE_MARKER_DEBUG_LINKAGE", 
    "DUAL_GUN_ARCADE_MARKER_LINKAGE", 
    "DUAL_GUN_ARCADE_MARKER_NAME", 
    "DUAL_GUN_SNIPER_MARKER_DEBUG_LINKAGE", 
    "DUAL_GUN_SNIPER_MARKER_LINKAGE", 
    "DUAL_GUN_SNIPER_MARKER_NAME", 
    "GUN_MARKER_DEBUG_LINKAGE", 
    "GUN_MARKER_LINKAGE", 
    "GUN_MARKER_SPG_DEBUG_LINKAGE", 
    "GUN_MARKER_SPG_LINKAGE", 
    "GUN_TAG_RELOADING_TYPES", 
    "GUN_TAG_SHOT_RESULT_TYPES", 
    "LOW_CHARGE_SHOT_GUN_ARCADE_MARKER_NAME", 
    "LOW_CHARGE_SHOT_GUN_MARKER_LINKAGE", 
    "LOW_CHARGE_SHOT_GUN_SNIPER_MARKER_NAME", 
    "PENETRATION_FX_LINKAGE", 
    "SNIPER_DUAL_ACC_GUN_MARKER_NAME", 
    "SNIPER_GUN_MARKER_NAME", 
    "SPG_GUN_MARKER_NAME", 
    "TWIN_GUN_ARCADE_MARKER_NAME", 
    "TWIN_GUN_MARKER_DEBUG_LINKAGE", 
    "TWIN_GUN_MARKER_LINKAGE", 
    "TWIN_GUN_SNIPER_MARKER_NAME", 
    "VIDEO_GUN_MARKER_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._createAmmoSettings

- Kind: function
- Signature: (gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gunSettings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._makeSettingsVO

- Kind: function
- Signature: (settingGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingGetter"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.chooseSetting

- Kind: function
- Signature: (viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.computeDamageAtDist

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "damages", 
      "dist", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:battle_modifiers_ext.battle_modifiers.BattleModifiers>"
    ], 
    "filename": "scripts/common/helpers_common.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.createPlugins

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "number", 
      "precision", 
      "rounding"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "ROUND_HALF_UP"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.eventHandler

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/events_handler.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.g_replayEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.getHealthPercent

- Kind: function
- Signature: (health, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "health", 
      "maxHealth"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/formatters.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.hasVehicleDescrMechanic

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescriptor", 
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.takewhile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

takewhile(predicate, iterable) --> takewhile object

Return successive entries from an iterable as long as the 
predicate evaluates to true for each entry.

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

### gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.viewitems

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

- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AIM — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AUTOLOADERBOOSTVIEWSTATES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AUTORELOADER_SURGE_STATE — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin._AccuracyStacksPlugin__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AccuracyStacksPlugin — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__collectDamageEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__invalidateAimDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__invalidateCurrentShell (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__invalidateCurrentVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__invalidateDamageReferences (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._AimDamagePlugin__updateAimDamageStage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin._invalidateAimDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._AimDistancePlugin__onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._AimDistancePlugin__startTrack (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._AimDistancePlugin__stopTrack (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._updateGunMarkerDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin._updateTargetDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDistancePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__autoReloadFirstShellCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__isGunAutoReloadTimerCritical (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__isGunAutoReloadTimerOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__notifyAutoLoader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onCurrentShellChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onCurrentShellReset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onGunAutoReloadBoostUpd (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onGunAutoReloadTimeSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onGunReloadCleared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onGunReloadTimeSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onGunSettingsSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onPredictedGunReloadTimeSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onReplayPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onShellChangeTimeUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onShellsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__reCalcFirstShellAutoReload (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__setReloadingState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__setup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin._AmmoPlugin__setupGuiSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AmmoPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin._ArtyCameraDistancePlugin__simpleUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin._ArtyCameraDistancePlugin__updateCameraDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin._ArtyCameraDistancePlugin__updateWithAutoChangeMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin._onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ArtyCameraDistancePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoReloadingBoostStates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin._AutoreloaderSurgePlugin__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin.onStateTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AutoreloaderSurgePlugin — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin._AuxiliaryRocketLauncherPlugin__updateAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AuxiliaryRocketLauncherPlugin — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin._BattleFuryPlugin__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin.onStateTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.BattleFuryPlugin — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CLIP_RELOADING_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CROSSHAIR_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CROSSHAIR_VIEW_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin._CameraTransitionPlugin__onSniperCameraTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CameraTransitionPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin._ChargePlugin__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin.onStateTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargePlugin — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._ChargeableBurstPlugin__invalidateChargeableBurstMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._ChargeableBurstPlugin__invalidateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._ChargeableBurstPlugin__onCurrentShellChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._ChargeableBurstPlugin__onCurrentShellReset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._ChargeableBurstPlugin__onShellsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ChargeableBurstPlugin — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener.subscribeTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ContainersListener — INHERITS → events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__onCrosshairPositionChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__onCrosshairScaleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__onCrosshairSizeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__onCrosshairZoomFactorChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin._CorePlugin__setup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CorePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin._isHideAmmo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin._playSound2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater._CurrentShellDamageUpdater__getCurrentShellDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater._CurrentShellDamageUpdater__onCurrentShellDamageChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater.finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater.initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CurrentShellDamageUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DUAL_GUN_MARKER_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DevShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DevShotResultIndicatorPlugin._getShotResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DevShotResultIndicatorPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin.setDualAccuracyState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyGunPlugin — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.IDualAccuracyView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater._DualAccuracyUpdater__onSetDualAccState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualAccuracyUpdater — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__getChargeMarkerState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__onMultiGunCollisionsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__updateDualGunChargeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__updateDualGunMarkerState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin._DualGunPlugin__updateSiegeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.DualGunSoundEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ENTITY_IN_FOCUS_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin._EventBusPlugin__handleCrosshairView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin._EventBusPlugin__handleCrosshairVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin._EventBusPlugin__handleGUIVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin._EventBusPlugin__setInvisibleFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin._EventBusPlugin__updateVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.EventBusPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin._GunMarkersInvalidatePlugin__getVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin._GunMarkersInvalidatePlugin__onGunMarkersSetChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin._GunMarkersInvalidatePlugin__onGunSettingsSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin._GunMarkersInvalidatePlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin._GunMarkersInvalidatePlugin__setup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.GunMarkersInvalidatePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IDualAccuracyView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IDualAccuracyView.setDualAccuracyState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IDualAccuracyView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicPassengerView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicPassengerView.setVisibleForPassenger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicPassengerView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IMechanicStatesListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.INGAME_GUI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.setAllMarkersActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin.parentObj (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IShootingReactionsView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IShootingReactionsView.onDiscreteShotsDone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IShootingReactionsView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ITwinGunView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ITwinGunView.setDoubleBarrelMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ITwinGunView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IVehicleTrackedMechanicsView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IVehicleTrackedMechanicsView.onTrackedMechanicsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IVehicleTrackedMechanicsView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Iterable — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Iterable — INHERITS → typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin._LowChargeShotPlugin__invalidateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin.onStateTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotPlugin — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.LowChargeShotReloadingState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__invalidateCurrentShell (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__isShotWithMutableDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__startTrack (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__stopTrack (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._MutableDamagePlugin__updateDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.MutableDamagePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.NET_TYPE_OVERRIDE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin.setVisibleForPassenger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.OverheatStacksPlugin — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection._invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.addPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.removePlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PluginsCollection — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin._PropellantGunPlugin__invalidateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin._PropellantGunPlugin__updateView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin.onCurrentShellDamageChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin.setVisibleForPassenger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PropellantGunPlugin — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer._tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.PythonTimer — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_common.TimerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin._ReticlePillboxPlugin__getNetVisibleMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin._ReticlePillboxPlugin__getPillboxSiegeNetType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin._ReticlePillboxPlugin__invalidateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin._ReticlePillboxPlugin__updateView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin.setVisibleForPassenger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ReticlePillboxPlugin — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SHELL_SET_RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGAim — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotIndicatorState — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData.shellTypeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData.shotIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData.shotResult (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData.state (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultEnum — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__flyTimeIsActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onCurrentShellChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onSPGShotsIndicatorStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__onShellsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__roundTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__setEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin._SPGShotResultIndicatorPlugin__updateUIIndicators (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SPGShotResultIndicatorPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.STATIONARY_RELOAD_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.STATIONARY_RELOAD_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin._SettingsPlugin__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin._getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SettingsPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin._ShellCalibrationPlugin__invalidateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShellCalibrationPlugin — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater._ShootingReactionsUpdater__onDiscreteShotsDone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater.finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater.initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShootingReactionsUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin.onDiscreteShotsDone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotDonePlugin — INHERITS → gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__onGunMarkerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__onTeamChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__setColors (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__setEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._ShotResultIndicatorPlugin__setMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._getShotResolverResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin._getShotResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ShotResultIndicatorPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__getNetSeparatorOverride (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__getSiegeEnabledNetOverride (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__getStaticNetOverride (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__hasStaticNetOverride (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin._SiegeModePlugin__updateView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SiegeModePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__addSpedometer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__changeBurnoutLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__changeSpeedoType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__destroyTimersListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__getMaxSpeeds (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onReplayTimeWarpStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onSpectatorModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__resetSpeedometer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__setEngineDamageWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__stopEngineDamageWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__updateBurnoutWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__updateCurStateSpeedMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech._SpeedometerWheeledTech__updateCurrentBurnoutLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.SpeedometerWheeledTech — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin._StanceDancePlugin__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin.onStateTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StanceDancePlugin — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin._StationaryReloadingPlugin__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin.onStateObservation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.StationaryReloadingPlugin — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin._TemperatureHeatingZonesPlugin__invalidateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin.onStatePrepared (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin.onStateTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TemperatureHeatingZonesPlugin — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval._TimeInterval__invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval.isStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval.restart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TimeInterval — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__getTwinGunMarkerState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__isAliveEnemyInFocus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__onMultiGunCollisionsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._TwinGunPlugin__updateTwinGunMarkerState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin._getViewUpdaters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin.setDoubleBarrelMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunPlugin — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.ITwinGunView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater._TwinGunUpdater__onActiveGunsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.TwinGunUpdater — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.Type — INHERITS → typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin._clearParentState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicCrosshairPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairUpdatersPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicKey — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__getVisibleByPassenger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__onVehiclePassengerUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__updateMechanicView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater.finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater.initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicPassengerUpdater — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicStatesUpdater — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin._VehicleMechanicsPlugin__addTrackedMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin._VehicleMechanicsPlugin__removeTrackedMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin._isPluginEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin.onTrackedMechanicsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin — INHERITS → gui.shared.utils.plugins.PluginsCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleMechanicsPlugin — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onGunReloadBoost (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__setHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__setPlayerInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__updateVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._setMaxHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater.finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater.initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater.onMechanicComponentsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleTrackedMechanicsUpdater — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection.finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection.initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.ViewUpdatersCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy.hideAutoLoadingBoost (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy.setClipAutoLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy.setReloading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy.setShellLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy.showAutoLoadingBoost (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ASAutoReloadProxy — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.getBurstSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.getClipCapacity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.getClipInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasAutoReload (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasAutoShoot (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasControllableReload (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasExtraShot (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.hasShellCalibration (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.isUnlimitedClip (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings.reloadingType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._CassetteSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._CassetteSettings.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._CassetteSettings — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._AmmoSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin._onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._DistancePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._FET — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy.hideAutoLoadingBoost (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy.setClipAutoLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy.setReloading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy.setShellLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy.showAutoLoadingBoost (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoReloadProxy — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker.hideAnimation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonAutoloaderBoostTicker — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker.setCritical (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker.setShowTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker.setTimerRed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonClipLoadingTicker — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker._PythonReloadTicker__getProgressInPercents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker.setReloadingBlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker.setShotAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonReloadTicker — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonShellInGunTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonShellInGunTicker._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonShellInGunTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonShellInGunTicker._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonShellInGunTicker — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker.startAnimation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._PythonTicker — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.hideAutoLoadingBoost (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.setClipAutoLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.setReloading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.setShellLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy.showAutoLoadingBoost (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._ReloadingAnimationsProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE.getMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._SIEGE_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins._VIEW_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.takewhile — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins — EXPOSES_RUNTIME_INSTANCE → ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins — IMPORTS → AvatarInputHandler.gun_marker_ctrl (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins — IMPORTS → gui.battle_control.controllers.crosshair_proxy (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.crosshair.plugins — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:50Z | runtime_introspection | Read-only REPL inventory: 612 symbols and 627 relationships.
