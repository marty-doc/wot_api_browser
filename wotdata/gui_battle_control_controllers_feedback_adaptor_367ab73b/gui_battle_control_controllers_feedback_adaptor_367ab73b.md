# gui.battle_control.controllers.feedback_adaptor runtime API

- Module: gui.battle_control.controllers.feedback_adaptor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:16Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.feedback_adaptor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleFeedbackAdaptor", 
    "BigWorld", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "EntityInFocusData", 
    "Event", 
    "FEEDBACK_TO_TRIGGER_ID", 
    "IBattleController", 
    "LOG_CURRENT_EXCEPTION", 
    "TankPartNames", 
    "TriggersManager", 
    "VEHICLE_HIT_EFFECT", 
    "_CELL_BLINKING_DURATION", 
    "_DamagedDevicesExtraFetcher", 
    "_FET", 
    "absolute_import", 
    "avatar_getter", 
    "createFeedbackAdaptor", 
    "feedback_events", 
    "lmap", 
    "namedtuple", 
    "typing", 
    "weakref"
  ]
}

### gui.battle_control.controllers.feedback_adaptor.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 78, 
  "attribute_names": [
    "_BattleFeedbackAdaptor__arenaDP", 
    "_BattleFeedbackAdaptor__arenaVisitor", 
    "_BattleFeedbackAdaptor__attrs", 
    "_BattleFeedbackAdaptor__devInfo", 
    "_BattleFeedbackAdaptor__eManager", 
    "_BattleFeedbackAdaptor__eventsCache", 
    "_BattleFeedbackAdaptor__getArmorScreenHitResultEventID", 
    "_BattleFeedbackAdaptor__getHitResultEventID", 
    "_BattleFeedbackAdaptor__pending", 
    "_BattleFeedbackAdaptor__visible", 
    "_setVehicleHealthChanged", 
    "destroyGoal", 
    "getCachedEvent", 
    "getControllerID", 
    "getDevelopmentInfo", 
    "getVehicleAttrs", 
    "getVehicleProxy", 
    "getVisibleVehicles", 
    "handleBattleEvents", 
    "handleBattleEventsSummary", 
    "hideVehicleDamagedDevices", 
    "hideVehicleMarker", 
    "invalidateActiveGunChanges", 
    "invalidateBuffEffect", 
    "invalidateDebuff", 
    "invalidateFLRegenerationKit", 
    "invalidatePassiveEngineering", 
    "invalidateSightPointerSpotted", 
    "invalidateStealthRadar", 
    "invalidateStun", 
    "markObjectiveOnMinimap", 
    "onActionAddedToMarker", 
    "onActionAddedToMarkerReceived", 
    "onAddCommandReceived", 
    "onCommandAdded", 
    "onCommandRemoved", 
    "onDevelopmentInfoSet", 
    "onDiscreteShotsDone", 
    "onEnemySPGShotReceived", 
    "onLocalKillGoalsUpdated", 
    "onMinimapFeedbackReceived", 
    "onMinimapVehicleAdded", 
    "onMinimapVehicleRemoved", 
    "onPlayerFeedbackReceived", 
    "onPlayerSummaryFeedbackReceived", 
    "onPostmortemSummaryReceived", 
    "onRemoveCommandReceived", 
    "onReplyFeedbackReceived", 
    "onReplyToCommand", 
    "onRoundFinished", 
    "onStaticMarkerAdded", 
    "onStaticMarkerRemoved", 
    "onVehicleDetected", 
    "onVehicleFeedbackReceived", 
    "onVehicleMarkerAdded", 
    "onVehicleMarkerRemoved", 
    "setDevelopmentInfo", 
    "setEnemySPGHit", 
    "setGoals", 
    "setInFocusForPlayer", 
    "setRoundFinished", 
    "setTargetInFocus", 
    "setVehicleAttrs", 
    "setVehicleHasAmmo", 
    "setVehicleNewHealth", 
    "setVehicleRecoveryCanceled", 
    "setVehicleRecoveryKeyPressed", 
    "setVehicleRecoveryState", 
    "setVehicleState", 
    "showActionMarker", 
    "showActionMessage", 
    "showVehicleDamagedDevices", 
    "showVehicleMarker", 
    "startControl", 
    "startVehicleVisual", 
    "stopControl", 
    "stopVehicleVisual", 
    "updateMarkerHitState"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor._BattleFeedbackAdaptor__getArmorScreenHitResultEventID

- Kind: method
- Signature: (self, vehicleID, maxDamagedComponent, hasPiercedHit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "maxDamagedComponent", 
      "hasPiercedHit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor._BattleFeedbackAdaptor__getHitResultEventID

- Kind: method
- Signature: (self, maxDamagedComponent, maxHitEffectCode, hasPiercedHit, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "maxDamagedComponent", 
      "maxHitEffectCode", 
      "hasPiercedHit", 
      "damageFactor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor._setVehicleHealthChanged

- Kind: method
- Signature: (self, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.getCachedEvent

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.getDevelopmentInfo

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.getVehicleAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.getVehicleProxy

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.getVisibleVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.handleBattleEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "events", 
      "additionalData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.handleBattleEventsSummary

- Kind: method
- Signature: (self, summary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "summary"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.hideVehicleDamagedDevices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.hideVehicleMarker

- Kind: method
- Signature: (self, hideVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.invalidateActiveGunChanges

- Kind: method
- Signature: (self, vehicleID, activeGunIndexes, switchDelay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "activeGunIndexes", 
      "switchDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.invalidateBuffEffect

- Kind: method
- Signature: (self, feedbackEventID, vehicleID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "feedbackEventID", 
      "vehicleID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.invalidateDebuff

- Kind: method
- Signature: (self, vehicleID, debuffInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "debuffInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.invalidateFLRegenerationKit

- Kind: method
- Signature: (self, vehicleID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.invalidatePassiveEngineering

- Kind: method
- Signature: (self, vehicleID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.invalidateSightPointerSpotted

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.invalidateStealthRadar

- Kind: method
- Signature: (self, vehicleID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.invalidateStun

- Kind: method
- Signature: (self, vehicleID, stunDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "stunDuration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.markObjectiveOnMinimap

- Kind: method
- Signature: (self, senderID, hqIdx, cmdName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "senderID", 
      "hqIdx", 
      "cmdName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.onActionAddedToMarker

- Kind: method
- Signature: (self, senderID, commandID, markerType, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "senderID", 
      "commandID", 
      "markerType", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.onCommandAdded

- Kind: method
- Signature: (self, addedID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "addedID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.onCommandRemoved

- Kind: method
- Signature: (self, removedID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "removedID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.onReplyToCommand

- Kind: method
- Signature: (self, uniqueCommandID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "uniqueCommandID", 
      "replierID", 
      "markerType", 
      "oldReplyCount", 
      "newReplyCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setDevelopmentInfo

- Kind: method
- Signature: (self, code, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setEnemySPGHit

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setRoundFinished

- Kind: method
- Signature: (self, winningTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "winningTeam", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setTargetInFocus

- Kind: method
- Signature: (self, vehicleID, isInFocus, entityTypeInFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isInFocus", 
      "entityTypeInFocus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setVehicleAttrs

- Kind: method
- Signature: (self, vehicleID, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "attrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setVehicleHasAmmo

- Kind: method
- Signature: (self, vehicleID, hasAmmo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "hasAmmo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setVehicleNewHealth

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setVehicleRecoveryCanceled

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setVehicleRecoveryKeyPressed

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setVehicleRecoveryState

- Kind: method
- Signature: (self, vehicleID, activated, state, timerDuration, endOfTimer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "activated", 
      "state", 
      "timerDuration", 
      "endOfTimer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "eventID", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.showActionMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "vMarker", 
      "mMarker", 
      "numberOfReplies", 
      "isTargetForPlayer", 
      "isPermanent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "0", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.showActionMessage

- Kind: method
- Signature: (self, vehicleID, message, isAlly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "message", 
      "isAlly"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.showVehicleDamagedDevices

- Kind: method
- Signature: (self, vehicleID, criticalExtras, destroyedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "criticalExtras", 
      "destroyedExtras"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.showVehicleMarker

- Kind: method
- Signature: (self, showVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.updateMarkerHitState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "eventID", 
      "maxDamagedComponent", 
      "maxHitEffectCode", 
      "gunInstallationIndex", 
      "damage", 
      "damageFactor", 
      "lastMaterialIsArmorScreen", 
      "hasPiercedHit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0", 
      "0", 
      "0", 
      "0", 
      "0", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.DEFAULT_GUN_INSTALLATION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.feedback_adaptor.EntityInFocusData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

EntityInFocusData(isInFocus, entityTypeInFocus)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entityTypeInFocus", 
    "isInFocus"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.controllers.feedback_adaptor.EntityInFocusData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.EntityInFocusData", 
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

### gui.battle_control.controllers.feedback_adaptor.EntityInFocusData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new EntityInFocusData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.EntityInFocusData", 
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

### gui.battle_control.controllers.feedback_adaptor.EntityInFocusData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new EntityInFocusData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.EntityInFocusData", 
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

### gui.battle_control.controllers.feedback_adaptor.EntityInFocusData.entityTypeInFocus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.EntityInFocusData"
}

### gui.battle_control.controllers.feedback_adaptor.EntityInFocusData.isInFocus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.EntityInFocusData"
}

### gui.battle_control.controllers.feedback_adaptor.IBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.feedback_adaptor.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.feedback_adaptor.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.TankPartNames", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partName", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.TankPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.VEHICLE_HIT_EFFECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ARMOR_NOT_PIERCED", 
    "ARMOR_PIERCED", 
    "ARMOR_PIERCED_DEVICE_DAMAGED", 
    "ARMOR_PIERCED_NO_DAMAGE", 
    "CRITICAL_HIT", 
    "FINAL_RICOCHET", 
    "INTERMEDIATE_RICOCHET", 
    "INVALID", 
    "MAX_CODE", 
    "PIERCED_DAMAGED_HITS", 
    "PIERCED_HITS", 
    "RICOCHETS", 
    "_GROUP_MAPPING", 
    "getEffectGroup"
  ], 
  "bases": []
}

### gui.battle_control.controllers.feedback_adaptor.VEHICLE_HIT_EFFECT.getEffectGroup

- Kind: method
- Signature: (cls, hitEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor.VEHICLE_HIT_EFFECT", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "hitEffect"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor._CELL_BLINKING_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.feedback_adaptor._DamagedDevicesExtraFetcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_DamagedDevicesExtraFetcher__convertExtra", 
    "_DamagedDevicesExtraFetcher__critical", 
    "_DamagedDevicesExtraFetcher__destroyed", 
    "_DamagedDevicesExtraFetcher__isInFire", 
    "_DamagedDevicesExtraFetcher__total", 
    "getDamagedDevices", 
    "isInFire"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.feedback_adaptor._DamagedDevicesExtraFetcher._DamagedDevicesExtraFetcher__convertExtra

- Kind: method
- Signature: (extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor._DamagedDevicesExtraFetcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "extra"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor._DamagedDevicesExtraFetcher.getDamagedDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor._DamagedDevicesExtraFetcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor._DamagedDevicesExtraFetcher.isInFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.feedback_adaptor._DamagedDevicesExtraFetcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor._FET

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

### gui.battle_control.controllers.feedback_adaptor.createFeedbackAdaptor

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/feedback_adaptor.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.feedback_adaptor.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.feedback_adaptor.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.feedback_adaptor.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor._BattleFeedbackAdaptor__getArmorScreenHitResultEventID (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor._BattleFeedbackAdaptor__getHitResultEventID (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor._setVehicleHealthChanged (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.getCachedEvent (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.getDevelopmentInfo (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.getVehicleAttrs (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.getVehicleProxy (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.getVisibleVehicles (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.handleBattleEvents (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.handleBattleEventsSummary (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.hideVehicleDamagedDevices (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.hideVehicleMarker (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.invalidateActiveGunChanges (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.invalidateBuffEffect (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.invalidateDebuff (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.invalidateFLRegenerationKit (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.invalidatePassiveEngineering (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.invalidateSightPointerSpotted (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.invalidateStealthRadar (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.invalidateStun (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.markObjectiveOnMinimap (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.onActionAddedToMarker (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.onCommandAdded (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.onCommandRemoved (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.onReplyToCommand (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setDevelopmentInfo (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setEnemySPGHit (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setRoundFinished (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setTargetInFocus (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setVehicleAttrs (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setVehicleHasAmmo (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setVehicleNewHealth (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setVehicleRecoveryCanceled (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setVehicleRecoveryKeyPressed (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setVehicleRecoveryState (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.setVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.showActionMarker (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.showActionMessage (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.showVehicleDamagedDevices (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.showVehicleMarker (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.startControl (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor.updateMarkerHitState (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.BattleFeedbackAdaptor — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.feedback_adaptor.EntityInFocusData — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.EntityInFocusData._asdict (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.EntityInFocusData — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.EntityInFocusData._make (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.EntityInFocusData — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.EntityInFocusData._replace (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.EntityInFocusData — DECLARES_PROPERTY → gui.battle_control.controllers.feedback_adaptor.EntityInFocusData.entityTypeInFocus (Runtime property descriptor)
- gui.battle_control.controllers.feedback_adaptor.EntityInFocusData — DECLARES_PROPERTY → gui.battle_control.controllers.feedback_adaptor.EntityInFocusData.isInFocus (Runtime property descriptor)
- gui.battle_control.controllers.feedback_adaptor.EntityInFocusData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.feedback_adaptor.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_adaptor.TankPartNames — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.TankPartNames — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.TankPartNames.getIdx (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_adaptor.VEHICLE_HIT_EFFECT — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor._DamagedDevicesExtraFetcher — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor._DamagedDevicesExtraFetcher._DamagedDevicesExtraFetcher__convertExtra (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor._DamagedDevicesExtraFetcher — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor._DamagedDevicesExtraFetcher.getDamagedDevices (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor._DamagedDevicesExtraFetcher — DECLARES_METHOD → gui.battle_control.controllers.feedback_adaptor._DamagedDevicesExtraFetcher.isInFire (Runtime class dictionary)
- gui.battle_control.controllers.feedback_adaptor._DamagedDevicesExtraFetcher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_adaptor._FET — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.feedback_adaptor — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.feedback_adaptor — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.feedback_adaptor — IMPORTS → TriggersManager (Runtime module namespace reference)
- gui.battle_control.controllers.feedback_adaptor — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.feedback_adaptor — IMPORTS → gui.battle_control.controllers.feedback_events (Runtime module namespace reference)
- gui.battle_control.controllers.feedback_adaptor — IMPORTS → typing (Runtime module namespace reference)
- gui.battle_control.controllers.feedback_adaptor — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:16Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 74 relationships.
