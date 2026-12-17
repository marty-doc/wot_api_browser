# BattleReplay runtime API

- Module: BattleReplay
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:46Z
- Symbols: 333
- Resources: 0

## Runtime symbols

### BattleReplay

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_PERIOD", 
    "AUTO_RECORD_TEMP_FILENAME", 
    "AreaDestructibles", 
    "ArenaType", 
    "AvatarInfo", 
    "BWReplay", 
    "BattleReplay", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "CallbackDataNames", 
    "CommandMapping", 
    "EffectsList", 
    "Event", 
    "FAST_FORWARD_STEP", 
    "FIXED_REPLAY_FILENAME", 
    "GUI_CTRL_MODE_FLAG", 
    "IAppLoader", 
    "IBattleSessionProvider", 
    "IConnectionManager", 
    "IGameplayLogic", 
    "ILobbyContext", 
    "ISettingsCore", 
    "Keys", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MIN_REPLAY_TIME", 
    "Math", 
    "NULL_ENTITY_ID", 
    "REPLAY_FILE_EXTENSION", 
    "REPLAY_TIME_MARK_CLIENT_READY", 
    "REPLAY_TIME_MARK_CURRENT_TIME", 
    "REPLAY_TIME_MARK_REPLAY_FINISHED", 
    "ReplayEventID", 
    "Settings", 
    "SimulatedAoI", 
    "SoftException", 
    "TriggersManager", 
    "_FORWARD_INPUT_CTRL_MODES", 
    "_IGNORED_SWITCHING_CTRL_MODES", 
    "_JSON_Encode", 
    "_logger", 
    "absolute_import", 
    "base64compat", 
    "collectReplayModeTag", 
    "constants", 
    "copy", 
    "datetime", 
    "defaultdict", 
    "dependency", 
    "g_playerEvents", 
    "g_replayCtrl", 
    "g_replayEvents", 
    "getFullClientVersion", 
    "getSpaceID", 
    "getUsedInReplaysConfigKeys", 
    "isFinished", 
    "isLoading", 
    "isPlayerAccount", 
    "isPlayerAvatar", 
    "isPlaying", 
    "isRecording", 
    "isServerSideReplay", 
    "json", 
    "logging", 
    "lrange", 
    "open", 
    "os", 
    "pickle", 
    "print_function", 
    "settings", 
    "viewitems", 
    "viewvalues", 
    "zlib"
  ]
}

### BattleReplay.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### BattleReplay.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### BattleReplay.AUTO_RECORD_TEMP_FILENAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### BattleReplay.AvatarInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### BattleReplay.BattleReplay

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 144, 
  "attribute_names": [
    "_BattleReplay__cleanupAfterTimeWarp", 
    "_BattleReplay__enableInGameEffects", 
    "_BattleReplay__getArenaVehiclesInfo", 
    "_BattleReplay__getBranchAndRevision", 
    "_BattleReplay__goToNextReplay", 
    "_BattleReplay__gotoBoundMode", 
    "_BattleReplay__gotoUnboundMode", 
    "_BattleReplay__isAllowedSavedCamera", 
    "_BattleReplay__isKillCamActive", 
    "_BattleReplay__logSVNInfo", 
    "_BattleReplay__onAccountBecomePlayer", 
    "_BattleReplay__onAmmoButtonPressed", 
    "_BattleReplay__onArenaPeriodChange", 
    "_BattleReplay__onAvatarBecomePlayer", 
    "_BattleReplay__onAvatarObserverVehicleChanged", 
    "_BattleReplay__onBattleResultsReceived", 
    "_BattleReplay__onCameraChanged", 
    "_BattleReplay__onObserverVehicleChanged", 
    "_BattleReplay__onSettingsChanging", 
    "_BattleReplay__onTimeWarpFinished", 
    "_BattleReplay__onVehicleEnterWorld", 
    "_BattleReplay__previousMode", 
    "_BattleReplay__showInfoMessage", 
    "_BattleReplay__showInfoMessages", 
    "_BattleReplay__startAutoRecord", 
    "_BattleReplay__timeWarp", 
    "acceptVersionDiffering", 
    "appLoader", 
    "arenaInfo", 
    "autoStartBattleReplay", 
    "bindToVehicleForServerSideReplay", 
    "compressed", 
    "connectionMgr", 
    "currentTime", 
    "delDataCallback", 
    "destroy", 
    "disableTimeWarp", 
    "enableAutoRecordingBattles", 
    "enableTimeWarp", 
    "fps", 
    "gameplay", 
    "getAimClipPosition", 
    "getArcadeGunMarkerSize", 
    "getArenaLength", 
    "getArenaPeriod", 
    "getAutoStartFileName", 
    "getControlMode", 
    "getDualAccMarkerSize", 
    "getEquipmentId", 
    "getGunMarkerParams", 
    "getGunMarkerPos", 
    "getGunPitch", 
    "getGunRotatorTargetPoint", 
    "getPlaybackSpeedIdx", 
    "getRecordedControlMode", 
    "getSPGGunMarkerParams", 
    "getSetting", 
    "getSpaceID", 
    "getTurretYaw", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isAllyToObservedVehicle", 
    "isAutoRecordingEnabled", 
    "isClientReady", 
    "isControllingCamera", 
    "isFinished", 
    "isFinishedNoPlayCheck", 
    "isLaggingNow", 
    "isLoading", 
    "isNeedToPlay", 
    "isNormalSpeed", 
    "isOffline", 
    "isPaused", 
    "isPlaying", 
    "isRecording", 
    "isServerAim", 
    "isServerSideReplay", 
    "isTimeWarpInProgress", 
    "isUpdateGunOnTimeWarp", 
    "isVehicleChanging", 
    "loadServerSettings", 
    "lobbyContext", 
    "onBattleChatMessage", 
    "onBattleLoadingFinished", 
    "onClientReady", 
    "onClientVersionDiffers", 
    "onControlModeChanged", 
    "onEntityAoIChangedCallback", 
    "onLockTarget", 
    "onPlayerVehicleIDChanged", 
    "onPostTickCallback", 
    "onReplayFinished", 
    "onReplayMetaData", 
    "onReplayTerminated", 
    "onRespawnMode", 
    "onSetEquipmentId", 
    "onSniperModeChanged", 
    "ping", 
    "play", 
    "playbackSpeed", 
    "playerVehicleID", 
    "predefinedVehicleID", 
    "printAIMType", 
    "record", 
    "registerWotReplayFileExtension", 
    "resetArenaPeriod", 
    "resetPlaybackSpeedIdx", 
    "resetUpdateGunOnTimeWarp", 
    "rewind", 
    "scriptModalWindowsEnabled", 
    "serializeCallbackData", 
    "sessionProvider", 
    "setAimClipPosition", 
    "setAmmoSetting", 
    "setArcadeGunMarkerSize", 
    "setArenaPeriod", 
    "setArenaStatisticsStr", 
    "setConsumablesPosition", 
    "setControlMode", 
    "setDataCallback", 
    "setDualAccMarkerSize", 
    "setEquipmentID", 
    "setFpsPingLag", 
    "setGunMarkerParams", 
    "setGunPitch", 
    "setGunReloadTime", 
    "setGunRotatorTargetPoint", 
    "setPlaybackSpeedIdx", 
    "setPlayerVehicleID", 
    "setResultingFileName", 
    "setSPGGunMarkerParams", 
    "setServerSetting", 
    "setSetting", 
    "setTurretYaw", 
    "setUseServerAim", 
    "settingsCore", 
    "stop", 
    "stopCameraControl", 
    "subscribe", 
    "timeWarp", 
    "unsubscribe", 
    "updateArenaInfo", 
    "useSyncroniusResourceLoading", 
    "warpTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BattleReplay.BattleReplay._BattleReplay__cleanupAfterTimeWarp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__enableInGameEffects

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__getArenaVehiclesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__getBranchAndRevision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__goToNextReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__gotoBoundMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__gotoUnboundMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__isAllowedSavedCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__isKillCamActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__logSVNInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__onAmmoButtonPressed

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__onArenaPeriodChange

- Kind: method
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "periodEndTime", 
      "periodLength", 
      "periodAdditionalInfo"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__onAvatarObserverVehicleChanged

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__onBattleResultsReceived

- Kind: method
- Signature: (self, isPlayerVehicle, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "results"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "controlModeName", 
      "currentVehicleId"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__onObserverVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__onSettingsChanging

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__onTimeWarpFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__onVehicleEnterWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__showInfoMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "msg", 
      "args"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__showInfoMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__startAutoRecord

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay._BattleReplay__timeWarp

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.acceptVersionDiffering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.arenaInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.autoStartBattleReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.bindToVehicleForServerSideReplay

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.compressed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.currentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.delDataCallback

- Kind: method
- Signature: (self, name, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "callback"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.disableTimeWarp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.enableAutoRecordingBattles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enable", 
      "delete"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.enableTimeWarp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.fps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.getAimClipPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getArcadeGunMarkerSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getArenaLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getArenaPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getAutoStartFileName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getDualAccMarkerSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getEquipmentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getGunMarkerParams

- Kind: method
- Signature: (self, defaultPos, defaultDir)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "defaultPos", 
      "defaultDir"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getGunMarkerPos

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 847, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getGunPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getGunRotatorTargetPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getPlaybackSpeedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 981, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getRecordedControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getSPGGunMarkerParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.getTurretYaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.handleKeyEvent

- Kind: method
- Signature: (self, isDown, key, mods, isRepeat, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "isRepeat", 
      "event"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.isAllyToObservedVehicle

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.isAutoRecordingEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.isClientReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.isControllingCamera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.isFinishedNoPlayCheck

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.isLaggingNow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.isLoading

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.isNeedToPlay

- Kind: method
- Signature: (self, entity_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity_id"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.isNormalSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.isPaused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.isPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.isRecording

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.isServerAim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.isServerSideReplay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.isTimeWarpInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.isUpdateGunOnTimeWarp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.isVehicleChanging

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.loadServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.onBattleChatMessage

- Kind: method
- Signature: (self, messageText, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "messageText", 
      "isCurrentPlayer"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.onBattleLoadingFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.onClientReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.onClientVersionDiffers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.onControlModeChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceControlMode"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.onEntityAoIChangedCallback

- Kind: method
- Signature: (self, witnessID, entityID, hasEnteredAoI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "witnessID", 
      "entityID", 
      "hasEnteredAoI"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.onLockTarget

- Kind: method
- Signature: (self, lock, playVoiceNotifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "lock", 
      "playVoiceNotifications"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.onPlayerVehicleIDChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.onPostTickCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.onReplayFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.onReplayMetaData

- Kind: method
- Signature: (self, metaData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "metaData"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.onReplayTerminated

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.onRespawnMode

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.onSetEquipmentId

- Kind: method
- Signature: (self, equipmentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipmentId"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.onSniperModeChanged

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.ping

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fileName"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.playbackSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.playerVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.printAIMType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.record

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fileName"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.registerWotReplayFileExtension

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.resetArenaPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.resetPlaybackSpeedIdx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "allowResetToZero"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 972, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.resetUpdateGunOnTimeWarp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.rewind

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.scriptModalWindowsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.BattleReplay.serializeCallbackData

- Kind: method
- Signature: (self, cbkName, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cbkName", 
      "data"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setAimClipPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setAmmoSetting

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setArcadeGunMarkerSize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setArenaPeriod

- Kind: method
- Signature: (self, period, length)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "period", 
      "length"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setArenaStatisticsStr

- Kind: method
- Signature: (self, arenaUniqueStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueStr"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setConsumablesPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pos", 
      "direction"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:Math.Vector3>"
    ], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setControlMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setDataCallback

- Kind: method
- Signature: (self, name, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "callback"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setDualAccMarkerSize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setEquipmentID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setFpsPingLag

- Kind: method
- Signature: (self, fps, ping, isLaggingNow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fps", 
      "ping", 
      "isLaggingNow"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setGunMarkerParams

- Kind: method
- Signature: (self, gunMarkerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunMarkerInfo"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setGunPitch

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 892, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setGunReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "startTime", 
      "duration", 
      "clipTime"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setGunRotatorTargetPoint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setPlaybackSpeedIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setPlayerVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setResultingFileName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fileName", 
      "overwriteExisting"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setSPGGunMarkerParams

- Kind: method
- Signature: (self, dispersionAngle, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dispersionAngle", 
      "size"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setServerSetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setSetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setTurretYaw

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.setUseServerAim

- Kind: method
- Signature: (self, server_aim)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "server_aim"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rewindToTime", 
      "delete", 
      "isDestroyed"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.stopCameraControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.timeWarp

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.updateArenaInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.useSyncroniusResourceLoading

- Kind: method
- Signature: (self, use)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.BattleReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "use"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.BattleReplay.warpTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.BattleReplay"
}

### BattleReplay.CTRL_MODE_NAME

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

### BattleReplay.CallbackDataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "APPLY_ZOOM", 
    "BW_CHAT2_REPLAY_ACTION_RECEIVED_CALLBACK", 
    "CLIENT_VEHICLE_STATE_GROUP", 
    "DYN_SQUAD_ACCEPT_ACTION_NAME", 
    "DYN_SQUAD_REJECT_ACTION_NAME", 
    "DYN_SQUAD_SEND_ACTION_NAME", 
    "GUN_DAMAGE_SOUND", 
    "HIDE_AUTO_AIM_MARKER", 
    "HIDE_BATTLE_HINT", 
    "HINT_CLOSE", 
    "HINT_COMPLETE", 
    "HINT_HIDE", 
    "HINT_ONHIDED", 
    "HINT_SHOW", 
    "MT_CONFIG_CALLBACK", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "SHOW_AUTO_AIM_MARKER", 
    "SHOW_BATTLE_HINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BattleReplay.FAST_FORWARD_STEP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### BattleReplay.FIXED_REPLAY_FILENAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### BattleReplay.GUI_CTRL_MODE_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AIMING_ENABLED", 
    "CURSOR_ATTACHED", 
    "CURSOR_DETACHED", 
    "CURSOR_VISIBLE", 
    "GUI_ENABLED", 
    "MOVING_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BattleReplay.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BattleReplay.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IBattleSessionProvider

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

### BattleReplay.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

### BattleReplay.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

### BattleReplay.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

### BattleReplay.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

### BattleReplay.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

### BattleReplay.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IBattleSessionProvider"
}

### BattleReplay.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IBattleSessionProvider", 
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

### BattleReplay.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BattleReplay.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

### BattleReplay.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

### BattleReplay.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

### BattleReplay.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

### BattleReplay.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

### BattleReplay.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

### BattleReplay.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

### BattleReplay.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

### BattleReplay.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

### BattleReplay.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

### BattleReplay.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.IConnectionManager"
}

### BattleReplay.IGameplayLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BattleReplay.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IGameplayLogic", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameplayStateIDs", 
      "observerLifetimeObj", 
      "enterFn", 
      "exitFn"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IGameplayLogic", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### BattleReplay.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IGameplayLogic", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BattleReplay.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.ILobbyContext"
}

### BattleReplay.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.ILobbyContext"
}

### BattleReplay.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.ISettingsCore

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

### BattleReplay.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ISettingsCore", 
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

### BattleReplay.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ISettingsCore", 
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

### BattleReplay.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ISettingsCore", 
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

### BattleReplay.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ISettingsCore", 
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

### BattleReplay.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ISettingsCore", 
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

### BattleReplay.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ISettingsCore", 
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

### BattleReplay.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ISettingsCore", 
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

### BattleReplay.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ISettingsCore", 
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

### BattleReplay.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ISettingsCore", 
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

### BattleReplay.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ISettingsCore", 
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

### BattleReplay.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.ISettingsCore"
}

### BattleReplay.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.ISettingsCore"
}

### BattleReplay.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ISettingsCore", 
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

### BattleReplay.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.ISettingsCore"
}

### BattleReplay.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ISettingsCore", 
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

### BattleReplay.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ISettingsCore", 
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

### BattleReplay.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ISettingsCore", 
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

### BattleReplay.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.ISettingsCore"
}

### BattleReplay.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ISettingsCore", 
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

### BattleReplay.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleReplay.ISettingsCore"
}

### BattleReplay.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.ISettingsCore", 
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

### BattleReplay.LOG_CURRENT_EXCEPTION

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

### BattleReplay.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### BattleReplay.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### BattleReplay.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### BattleReplay.MIN_REPLAY_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BattleReplay.NULL_ENTITY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BattleReplay.REPLAY_FILE_EXTENSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### BattleReplay.ReplayEventID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "REPLAY_FINISHED", 
    "REPLAY_NEXT", 
    "REPLAY_REWIND", 
    "REPLAY_VERSION_CONFIRMATION", 
    "REPLAY_VERSION_CONFIRMED", 
    "SERVER_REPLAY_ENTERING", 
    "SERVER_REPLAY_EXITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BattleReplay.SimulatedAoI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "changeVehicle", 
    "flush", 
    "handleAoIEvent", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BattleReplay.SimulatedAoI.changeVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.SimulatedAoI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.SimulatedAoI.flush

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.SimulatedAoI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controlMode"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "postmortem"
    ], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.SimulatedAoI.handleAoIEvent

- Kind: method
- Signature: (self, witnessID, entityID, hasEnteredAoI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.SimulatedAoI", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "witnessID", 
      "entityID", 
      "hasEnteredAoI"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.SimulatedAoI.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleReplay.SimulatedAoI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.SoftException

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

### BattleReplay._JSON_Encode

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### BattleReplay.collectReplayModeTag

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "guiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.defaultdict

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

### BattleReplay.g_playerEvents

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

### BattleReplay.g_replayCtrl

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    {
      "name": "_BattleReplay__replayCtrl", 
      "type": "BigWorld.WGReplayController"
    }, 
    {
      "name": "_BattleReplay__cameraMatrixBeforeRewind", 
      "type": "Math.Matrix"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedModifiersStr", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_BattleReplay__updateGunOnTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__warpTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "onCommandReceived", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__playerDatabaseID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__wasKillCamActived", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedModifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_BattleReplay__fileName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_BattleReplay__playList", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_BattleReplay__lastObservedVehicleID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__isAutoRecordingEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__equipmentId", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__isFinished", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onAmmoSettingChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "onStopped", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__previousPeriod", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "replayTimeout", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedIdx", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__aoi", 
      "type": "BattleReplay.SimulatedAoI"
    }, 
    {
      "name": "_BattleReplay__isChatPlaybackEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__quitAfterStop", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__gunWasLockedBeforePause", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__enableTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isFinishAfterKillCamEnds", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onServerAimChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__arenaPeriod", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__arenaStartTime", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__savedPlaybackSpeedIdx", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__replayDir", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_BattleReplay__serverSettings", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BattleReplay__rewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isMenuShowed", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isPlayingPlayList", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__ctrlModeBeforeRewind", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__originalPickleLoads", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__settings", 
      "type": "ResMgr.DataSection"
    }, 
    {
      "name": "_BattleReplay__isVehicleChanging", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "BattleReplay.BattleReplay"
}

### BattleReplay.g_replayEvents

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

### BattleReplay.getFullClientVersion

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.getSpaceID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.getUsedInReplaysConfigKeys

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
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.isFinished

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.isLoading

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.isPlayerAccount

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.isPlayerAvatar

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.isPlaying

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.isRecording

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.isServerSideReplay

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/BattleReplay.py", 
    "first_line": 1798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleReplay.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "range(stop) -> list of integers\nrange(start, stop[, step]) -> list of integers\n\nReturn a list containing an arithmetic progression of integers.\nrange(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.\nWhen step is given, it specifies the increment (or decrement).\nFor example, range(4) returns [0, 1, 2, 3].  The end point is omitted!\nThese are exactly the valid indices for a list of 4 elements.", 
    "kind": "native_callable"
  }
}

### BattleReplay.open

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Open file and return a stream.  Raise IOError upon failure.

file is either a text or byte string giving the name (and the path
if the file isn't in the current working directory) of the file to
be opened or an integer file descriptor of the file to be
wrapped. (If a file descriptor is given, it is closed when the
returned I/O object is closed, unless closefd is set to False.)

mode is an optional string that specifies the mode in which the file
is opened. It defaults to 'r' which means open for reading in text
mode.  Other common values are 'w' for writing (truncating the file if
it already exists), and 'a' for appending (which on some Unix systems,
means that all writes append to the end of the file regardless of the
current seek position). In text mode, if encoding is not specified the
encoding used is platform dependent. (For reading and writing raw
bytes use binary mode and leave encoding unspecified.) The available
modes are:

========= ===============================================================
Character Meaning
--------- ---------------------------------------------------------------
'r'       open for reading (default)
'w'       open for writing, truncating the file first
'a'       open for writing, appending to the end of the file if it exists
'b'       binary mode
't'       text mode (default)
'+'       open a disk file for updating (reading and writing)
'U'       universal newline mode (for backwards compatibility; unneeded
          for new code)
========= ===============================================================

The default mode is 'rt' (open for reading text). For binary random
access, the mode 'w+b' opens and truncates the file to 0 bytes, while
'r+b' opens the file without truncation.

Python distinguishes between files opened in binary and text modes,
even when the underlying operating system doesn't. Files opened in
binary mode (appending 'b' to the mode argument) return contents as
bytes objects without any decoding. In text mode (the 

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Open file and return a stream.  Raise IOError upon failure.\n\nfile is either a text or byte string giving the name (and the path\nif the file isn't in the current working directory) of the file to\nbe opened or an integer file descriptor of the file to be\nwrapped. (If a file descriptor is given, it is closed when the\nreturned I/O object is closed, unless closefd is set to False.)\n\nmode is an optional string that specifies the mode in which the file\nis opened. It defaults to 'r' which means open for reading in text\nmode.  Other common values are 'w' for writing (truncating the file if\nit already exists), and 'a' for appending (which on some Unix systems,\nmeans that all writes append to the end of the file regardless of the\ncurrent seek position). In text mode, if encoding is not specified the\nencoding used is platform dependent. (For reading and writing raw\nbytes use binary mode and leave encoding unspecified.) The available\nmodes are:\n\n========= ===============================================================\nCharacter Meaning\n--------- ---------------------------------------------------------------\n'r'       open for reading (default)\n'w'       open for writing, truncating the file first\n'a'       open for writing, appending to the end of the file if it exists\n'b'       binary mode\n't'       text mode (default)\n'+'       open a disk file for updating (reading and writing)\n'U'       universal newline mode (for backwards compatibility; unneeded\n          for new code)\n========= ===============================================================\n\nThe default mode is 'rt' (open for reading text). For binary random\naccess, the mode 'w+b' opens and truncates the file to 0 bytes, while\n'r+b' opens the file without truncation.\n\nPython distinguishes between files opened in binary and text modes,\neven when the underlying operating system doesn't. Files opened in\nbinary mode (appending 'b' to the mode argument) return contents as\nbytes objects without any decoding. In text mode (the ", 
    "kind": "native_callable"
  }
}

### BattleReplay.viewitems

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

### BattleReplay.viewvalues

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

- BattleReplay.AvatarInfo — INHERITS → BigWorld.Entity (Runtime class __bases__)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__cleanupAfterTimeWarp (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__enableInGameEffects (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__getArenaVehiclesInfo (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__getBranchAndRevision (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__goToNextReplay (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__gotoBoundMode (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__gotoUnboundMode (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__isAllowedSavedCamera (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__isKillCamActive (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__logSVNInfo (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__onAccountBecomePlayer (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__onAmmoButtonPressed (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__onArenaPeriodChange (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__onAvatarBecomePlayer (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__onAvatarObserverVehicleChanged (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__onBattleResultsReceived (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__onCameraChanged (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__onObserverVehicleChanged (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__onSettingsChanging (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__onTimeWarpFinished (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__onVehicleEnterWorld (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__showInfoMessage (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__showInfoMessages (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__startAutoRecord (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay._BattleReplay__timeWarp (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.acceptVersionDiffering (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.autoStartBattleReplay (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.bindToVehicleForServerSideReplay (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.delDataCallback (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.destroy (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.disableTimeWarp (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.enableAutoRecordingBattles (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.enableTimeWarp (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getAimClipPosition (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getArcadeGunMarkerSize (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getArenaLength (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getArenaPeriod (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getAutoStartFileName (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getControlMode (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getDualAccMarkerSize (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getEquipmentId (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getGunMarkerParams (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getGunMarkerPos (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getGunPitch (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getGunRotatorTargetPoint (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getPlaybackSpeedIdx (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getRecordedControlMode (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getSPGGunMarkerParams (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getSetting (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getSpaceID (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.getTurretYaw (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.handleKeyEvent (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.handleMouseEvent (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.isAllyToObservedVehicle (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.isFinished (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.isFinishedNoPlayCheck (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.isNeedToPlay (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.isVehicleChanging (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.loadServerSettings (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.onBattleChatMessage (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.onBattleLoadingFinished (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.onClientReady (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.onClientVersionDiffers (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.onControlModeChanged (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.onEntityAoIChangedCallback (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.onLockTarget (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.onPlayerVehicleIDChanged (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.onPostTickCallback (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.onReplayFinished (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.onReplayMetaData (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.onReplayTerminated (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.onRespawnMode (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.onSetEquipmentId (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.onSniperModeChanged (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.play (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.printAIMType (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.record (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.registerWotReplayFileExtension (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.resetArenaPeriod (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.resetPlaybackSpeedIdx (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.resetUpdateGunOnTimeWarp (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.serializeCallbackData (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setAimClipPosition (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setAmmoSetting (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setArcadeGunMarkerSize (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setArenaPeriod (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setArenaStatisticsStr (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setConsumablesPosition (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setControlMode (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setDataCallback (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setDualAccMarkerSize (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setEquipmentID (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setFpsPingLag (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setGunMarkerParams (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setGunPitch (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setGunReloadTime (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setGunRotatorTargetPoint (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setPlaybackSpeedIdx (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setPlayerVehicleID (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setResultingFileName (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setSPGGunMarkerParams (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setServerSetting (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setSetting (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setTurretYaw (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.setUseServerAim (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.stop (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.stopCameraControl (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.subscribe (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.timeWarp (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.unsubscribe (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.updateArenaInfo (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_METHOD → BattleReplay.BattleReplay.useSyncroniusResourceLoading (Runtime class dictionary)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.arenaInfo (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.compressed (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.currentTime (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.fps (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.isAutoRecordingEnabled (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.isClientReady (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.isControllingCamera (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.isLaggingNow (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.isLoading (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.isNormalSpeed (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.isOffline (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.isPaused (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.isPlaying (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.isRecording (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.isServerAim (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.isServerSideReplay (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.isTimeWarpInProgress (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.isUpdateGunOnTimeWarp (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.ping (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.playbackSpeed (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.playerVehicleID (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.rewind (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.scriptModalWindowsEnabled (Runtime property descriptor)
- BattleReplay.BattleReplay — DECLARES_PROPERTY → BattleReplay.BattleReplay.warpTime (Runtime property descriptor)
- BattleReplay.BattleReplay — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleReplay.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleReplay.CallbackDataNames — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleReplay.GUI_CTRL_MODE_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.attachCursor (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.changeSpace (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.createBattle (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.createLobby (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.destroyBattle (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.destroyLobby (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.detachCursor (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.fini (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.getApp (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.getAppStateID (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.getDefBattleApp (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.getSpaceID (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.getWaitingWorker (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.handleKey (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.init (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.showLobby (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.switchAccountEntity (Runtime class dictionary)
- BattleReplay.IAppLoader — DECLARES_METHOD → BattleReplay.IAppLoader.syncCursor (Runtime class dictionary)
- BattleReplay.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.exit (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.getCtx (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.start (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.stop (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_METHOD → BattleReplay.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- BattleReplay.IBattleSessionProvider — DECLARES_PROPERTY → BattleReplay.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- BattleReplay.IBattleSessionProvider — DECLARES_PROPERTY → BattleReplay.IBattleSessionProvider.battleCache (Runtime property descriptor)
- BattleReplay.IBattleSessionProvider — DECLARES_PROPERTY → BattleReplay.IBattleSessionProvider.dynamic (Runtime property descriptor)
- BattleReplay.IBattleSessionProvider — DECLARES_PROPERTY → BattleReplay.IBattleSessionProvider.invitations (Runtime property descriptor)
- BattleReplay.IBattleSessionProvider — DECLARES_PROPERTY → BattleReplay.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- BattleReplay.IBattleSessionProvider — DECLARES_PROPERTY → BattleReplay.IBattleSessionProvider.shared (Runtime property descriptor)
- BattleReplay.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleReplay.IConnectionManager — DECLARES_METHOD → BattleReplay.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- BattleReplay.IConnectionManager — DECLARES_METHOD → BattleReplay.IConnectionManager.disconnect (Runtime class dictionary)
- BattleReplay.IConnectionManager — DECLARES_METHOD → BattleReplay.IConnectionManager.initiateConnection (Runtime class dictionary)
- BattleReplay.IConnectionManager — DECLARES_METHOD → BattleReplay.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- BattleReplay.IConnectionManager — DECLARES_METHOD → BattleReplay.IConnectionManager.isConnected (Runtime class dictionary)
- BattleReplay.IConnectionManager — DECLARES_METHOD → BattleReplay.IConnectionManager.isDisconnected (Runtime class dictionary)
- BattleReplay.IConnectionManager — DECLARES_METHOD → BattleReplay.IConnectionManager.isStandalone (Runtime class dictionary)
- BattleReplay.IConnectionManager — DECLARES_METHOD → BattleReplay.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- BattleReplay.IConnectionManager — DECLARES_METHOD → BattleReplay.IConnectionManager.setLastLogin (Runtime class dictionary)
- BattleReplay.IConnectionManager — DECLARES_METHOD → BattleReplay.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- BattleReplay.IConnectionManager — DECLARES_METHOD → BattleReplay.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- BattleReplay.IConnectionManager — DECLARES_PROPERTY → BattleReplay.IConnectionManager.areaID (Runtime property descriptor)
- BattleReplay.IConnectionManager — DECLARES_PROPERTY → BattleReplay.IConnectionManager.availableHosts (Runtime property descriptor)
- BattleReplay.IConnectionManager — DECLARES_PROPERTY → BattleReplay.IConnectionManager.connectionMethod (Runtime property descriptor)
- BattleReplay.IConnectionManager — DECLARES_PROPERTY → BattleReplay.IConnectionManager.databaseID (Runtime property descriptor)
- BattleReplay.IConnectionManager — DECLARES_PROPERTY → BattleReplay.IConnectionManager.lastLoginName (Runtime property descriptor)
- BattleReplay.IConnectionManager — DECLARES_PROPERTY → BattleReplay.IConnectionManager.loginName (Runtime property descriptor)
- BattleReplay.IConnectionManager — DECLARES_PROPERTY → BattleReplay.IConnectionManager.peripheryID (Runtime property descriptor)
- BattleReplay.IConnectionManager — DECLARES_PROPERTY → BattleReplay.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- BattleReplay.IConnectionManager — DECLARES_PROPERTY → BattleReplay.IConnectionManager.serverUserName (Runtime property descriptor)
- BattleReplay.IConnectionManager — DECLARES_PROPERTY → BattleReplay.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- BattleReplay.IConnectionManager — DECLARES_PROPERTY → BattleReplay.IConnectionManager.url (Runtime property descriptor)
- BattleReplay.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleReplay.IGameplayLogic — DECLARES_METHOD → BattleReplay.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- BattleReplay.IGameplayLogic — DECLARES_METHOD → BattleReplay.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- BattleReplay.IGameplayLogic — DECLARES_METHOD → BattleReplay.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- BattleReplay.IGameplayLogic — DECLARES_METHOD → BattleReplay.IGameplayLogic.addStateObserver (Runtime class dictionary)
- BattleReplay.IGameplayLogic — DECLARES_METHOD → BattleReplay.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- BattleReplay.IGameplayLogic — DECLARES_METHOD → BattleReplay.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- BattleReplay.IGameplayLogic — DECLARES_METHOD → BattleReplay.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- BattleReplay.IGameplayLogic — DECLARES_METHOD → BattleReplay.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- BattleReplay.IGameplayLogic — DECLARES_METHOD → BattleReplay.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- BattleReplay.IGameplayLogic — DECLARES_METHOD → BattleReplay.IGameplayLogic.postStateEvent (Runtime class dictionary)
- BattleReplay.IGameplayLogic — DECLARES_METHOD → BattleReplay.IGameplayLogic.quitFromGame (Runtime class dictionary)
- BattleReplay.IGameplayLogic — DECLARES_METHOD → BattleReplay.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- BattleReplay.IGameplayLogic — DECLARES_METHOD → BattleReplay.IGameplayLogic.start (Runtime class dictionary)
- BattleReplay.IGameplayLogic — DECLARES_METHOD → BattleReplay.IGameplayLogic.stop (Runtime class dictionary)
- BattleReplay.IGameplayLogic — DECLARES_METHOD → BattleReplay.IGameplayLogic.tick (Runtime class dictionary)
- BattleReplay.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.clear (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.getBattlesCount (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.getCredentials (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.getGuiCtx (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.getPeripheryName (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.getRegionCode (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.getServerSettings (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.isAccountComplete (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.setAccountComplete (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.setCredentials (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.setServerSettings (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.update (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_METHOD → BattleReplay.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- BattleReplay.ILobbyContext — DECLARES_PROPERTY → BattleReplay.ILobbyContext.collectUiStats (Runtime property descriptor)
- BattleReplay.ILobbyContext — DECLARES_PROPERTY → BattleReplay.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- BattleReplay.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleReplay.ISettingsCore — DECLARES_METHOD → BattleReplay.ISettingsCore.applySetting (Runtime class dictionary)
- BattleReplay.ISettingsCore — DECLARES_METHOD → BattleReplay.ISettingsCore.applySettings (Runtime class dictionary)
- BattleReplay.ISettingsCore — DECLARES_METHOD → BattleReplay.ISettingsCore.applyStorages (Runtime class dictionary)
- BattleReplay.ISettingsCore — DECLARES_METHOD → BattleReplay.ISettingsCore.clear (Runtime class dictionary)
- BattleReplay.ISettingsCore — DECLARES_METHOD → BattleReplay.ISettingsCore.clearStorages (Runtime class dictionary)
- BattleReplay.ISettingsCore — DECLARES_METHOD → BattleReplay.ISettingsCore.confirmChanges (Runtime class dictionary)
- BattleReplay.ISettingsCore — DECLARES_METHOD → BattleReplay.ISettingsCore.fini (Runtime class dictionary)
- BattleReplay.ISettingsCore — DECLARES_METHOD → BattleReplay.ISettingsCore.getApplyMethod (Runtime class dictionary)
- BattleReplay.ISettingsCore — DECLARES_METHOD → BattleReplay.ISettingsCore.getSetting (Runtime class dictionary)
- BattleReplay.ISettingsCore — DECLARES_METHOD → BattleReplay.ISettingsCore.init (Runtime class dictionary)
- BattleReplay.ISettingsCore — DECLARES_METHOD → BattleReplay.ISettingsCore.isSettingChanged (Runtime class dictionary)
- BattleReplay.ISettingsCore — DECLARES_METHOD → BattleReplay.ISettingsCore.packSettings (Runtime class dictionary)
- BattleReplay.ISettingsCore — DECLARES_METHOD → BattleReplay.ISettingsCore.previewSetting (Runtime class dictionary)
- BattleReplay.ISettingsCore — DECLARES_METHOD → BattleReplay.ISettingsCore.revertSettings (Runtime class dictionary)
- BattleReplay.ISettingsCore — DECLARES_METHOD → BattleReplay.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- BattleReplay.ISettingsCore — DECLARES_METHOD → BattleReplay.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- BattleReplay.ISettingsCore — DECLARES_PROPERTY → BattleReplay.ISettingsCore.interfaceScale (Runtime property descriptor)
- BattleReplay.ISettingsCore — DECLARES_PROPERTY → BattleReplay.ISettingsCore.isReady (Runtime property descriptor)
- BattleReplay.ISettingsCore — DECLARES_PROPERTY → BattleReplay.ISettingsCore.options (Runtime property descriptor)
- BattleReplay.ISettingsCore — DECLARES_PROPERTY → BattleReplay.ISettingsCore.serverSettings (Runtime property descriptor)
- BattleReplay.ISettingsCore — DECLARES_PROPERTY → BattleReplay.ISettingsCore.storages (Runtime property descriptor)
- BattleReplay.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleReplay.ReplayEventID — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleReplay.SimulatedAoI — DECLARES_METHOD → BattleReplay.SimulatedAoI.changeVehicle (Runtime class dictionary)
- BattleReplay.SimulatedAoI — DECLARES_METHOD → BattleReplay.SimulatedAoI.flush (Runtime class dictionary)
- BattleReplay.SimulatedAoI — DECLARES_METHOD → BattleReplay.SimulatedAoI.handleAoIEvent (Runtime class dictionary)
- BattleReplay.SimulatedAoI — DECLARES_METHOD → BattleReplay.SimulatedAoI.reset (Runtime class dictionary)
- BattleReplay.SimulatedAoI — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleReplay.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- BattleReplay.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- BattleReplay — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- BattleReplay — EXPOSES_RUNTIME_INSTANCE → BattleReplay.BattleReplay (Instance found in module global namespace)
- BattleReplay — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- BattleReplay — EXPOSES_RUNTIME_INSTANCE → ReplayEvents._ReplayEvents (Instance found in module global namespace)
- BattleReplay — IMPORTS → AreaDestructibles (Runtime module namespace reference)
- BattleReplay — IMPORTS → ArenaType (Runtime module namespace reference)
- BattleReplay — IMPORTS → BWReplay (Runtime module namespace reference)
- BattleReplay — IMPORTS → BigWorld (Runtime module namespace reference)
- BattleReplay — IMPORTS → CommandMapping (Runtime module namespace reference)
- BattleReplay — IMPORTS → Event (Runtime module namespace reference)
- BattleReplay — IMPORTS → Keys (Runtime module namespace reference)
- BattleReplay — IMPORTS → Math (Runtime module namespace reference)
- BattleReplay — IMPORTS → Settings (Runtime module namespace reference)
- BattleReplay — IMPORTS → TriggersManager (Runtime module namespace reference)
- BattleReplay — IMPORTS → constants (Runtime module namespace reference)
- BattleReplay — IMPORTS → copy (Runtime module namespace reference)
- BattleReplay — IMPORTS → datetime (Runtime module namespace reference)
- BattleReplay — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- BattleReplay — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)
- BattleReplay — IMPORTS → helpers.EffectsList (Runtime module namespace reference)
- BattleReplay — IMPORTS → helpers.dependency (Runtime module namespace reference)
- BattleReplay — IMPORTS → json (Runtime module namespace reference)
- BattleReplay — IMPORTS → logging (Runtime module namespace reference)
- BattleReplay — IMPORTS → os (Runtime module namespace reference)
- BattleReplay — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)
- BattleReplay — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:46Z | runtime_introspection | Read-only REPL inventory: 333 symbols and 326 relationships.
