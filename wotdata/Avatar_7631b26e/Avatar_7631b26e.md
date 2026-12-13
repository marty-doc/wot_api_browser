# Avatar runtime API

- Module: Avatar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:29Z
- Symbols: 1215
- Resources: 0

## Runtime symbols

### Avatar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 177, 
  "attribute_names": [
    "AIMING_MODE", 
    "ARENA_PERIOD", 
    "AVATAR_COMPONENTS", 
    "AVATAR_PRIVATE_STATS", 
    "Account", 
    "AccountCommands", 
    "AimSound", 
    "ArcadeControlMode", 
    "AreaDestructibles", 
    "Avatar", 
    "AvatarChatKeyHandling", 
    "AvatarEpicData", 
    "AvatarInputHandler", 
    "AvatarObserver", 
    "AvatarPositionControl", 
    "AvatarPostmortemComponent", 
    "AvatarRecoveryMechanic", 
    "AvatarSyncData", 
    "BATTLE_VIEW_ALIASES", 
    "BattleModifiers", 
    "BattleParams", 
    "BattleReplay", 
    "BattleResultsCache", 
    "BattleSessionSetup", 
    "BigWorld", 
    "CANT_SHOOT_ERROR", 
    "CallbackDataNames", 
    "ClientArena", 
    "ClientChat", 
    "ClientInvitations", 
    "ClientVisibilityFlags", 
    "CombatEquipmentManager", 
    "CommandMapping", 
    "DEFAULT_MARKER", 
    "DEFAULT_VECTOR_3", 
    "DEVELOPMENT_INFO", 
    "DIRECT_DETECTION_TYPE", 
    "DROWN_WARNING_LEVEL", 
    "DUALGUN_CHARGER_ACTION_TYPE", 
    "DUALGUN_CHARGER_STATUS", 
    "DUAL_GUN", 
    "DeathFreeCamMode", 
    "DeathZoneTimerViewState", 
    "DebugLine", 
    "DestroyTimerViewState", 
    "DualGun", 
    "EFFECT_MATERIALS", 
    "ENTITY_IN_FOCUS_TYPE", 
    "EPIC_SOUND", 
    "EffectsList", 
    "Event", 
    "FilterLagEmulator", 
    "FlockManager", 
    "GUI_CTRL_MODE_FLAG", 
    "IAppLoader", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "IConnectionManager", 
    "ILobbyContext", 
    "ISettingsCore", 
    "IStatisticsCollector", 
    "ITEM_TYPE_INDICES", 
    "IngameSoundNotifications", 
    "Keys", 
    "KillCamMode", 
    "LOG_CODEPOINT_WARNING", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "LOG_NOTE", 
    "LOG_WARNING", 
    "LookAtKillerMode", 
    "MOVEMENT_FLAGS", 
    "Math", 
    "MessengerEntry", 
    "Milestones", 
    "MusicControllerWWISE", 
    "PROTO_TYPE", 
    "PlayerAvatar", 
    "PostMortemControlMode", 
    "ProjectileMover", 
    "R", 
    "RangeStreamIDCallbacks", 
    "ResMgr", 
    "RespawnDeathMode", 
    "STREAM_ID_AVATAR_BATTLE_RESULTS", 
    "STREAM_ID_AVATAR_EMPTY_BATTLE_RESULTS", 
    "STREAM_ID_CHAT_MAX", 
    "STREAM_ID_CHAT_MIN", 
    "ShotParams", 
    "SoftException", 
    "SoundGroups", 
    "SystemMessages", 
    "TARGET_LOST_FLAGS", 
    "TIMER_VIEW_STATE", 
    "TRIGGER_TYPE", 
    "TeamHealthbarMechanic", 
    "TriggersController", 
    "TriggersManager", 
    "VEHICLE_HIT_FLAGS", 
    "VEHICLE_MISC_STATUS", 
    "VEHICLE_SETTING", 
    "VEHICLE_SIEGE_STATE", 
    "VEHICLE_VIEW_STATE", 
    "VOIP", 
    "Vehicle", 
    "VehicleDeinitFailureException", 
    "VehicleGunRotator", 
    "VehicleHealthBroadcastListenerComponent", 
    "VehicleMechanicKeys", 
    "VehicleObserverGunRotator", 
    "VehicleRemovalController", 
    "VehiclesSpawnListStorage", 
    "VideoCameraControlMode", 
    "VisualScriptController", 
    "WWISE", 
    "Weather", 
    "WoT", 
    "_CAPS", 
    "_CRUISE_CONTROL_MODE", 
    "_DEFAULT_AIMING_INFO", 
    "_INIT_STEPS", 
    "_MAX_ROTATION_SPEED_MULTIPLIER", 
    "_MAX_SPEED_MULTIPLIER", 
    "_SHOT_WAITING_MAX_TIMEOUT", 
    "_SHOT_WAITING_MIN_TIMEOUT", 
    "_SPEEDOMETER_CORRECTION_DELTA", 
    "_boundingBoxAsVector4", 
    "_logger", 
    "absolute_import", 
    "almostZero", 
    "app_settings", 
    "backport", 
    "bound_effects", 
    "cameras", 
    "chatManager", 
    "clamp", 
    "collectTeamVoipSupport", 
    "computeBarrelLocalPoint", 
    "constants", 
    "decodeGunAngles", 
    "dependency", 
    "division", 
    "g_offlineMapCreator", 
    "g_playerEvents", 
    "g_wgncProvider", 
    "getPlayerVehicleMechanicComponent", 
    "getTypeOfCompactDescr", 
    "getVehicleShootingPositions", 
    "gui_event_dispatcher", 
    "isAutoShootGun", 
    "keys_handlers", 
    "listToDict", 
    "logging", 
    "lrange", 
    "makeCallbackWeak", 
    "math", 
    "messages", 
    "partial", 
    "pickle", 
    "preload", 
    "proto_getter", 
    "typing", 
    "uniprof", 
    "unpackChunkObstacles", 
    "unpackHullAimingPitch", 
    "vehicles", 
    "viewitems", 
    "weakref", 
    "zlib"
  ]
}

### Avatar.AIMING_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "SHOOTING", 
    "TARGET_LOCK", 
    "USER_DISABLED"
  ], 
  "bases": []
}

### Avatar.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### Avatar.AimSound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "TARGET_LOCKED", 
    "TARGET_LOST", 
    "TARGET_UNLOCKED", 
    "aimSounds", 
    "play"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.AimSound.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AimSound"
}

### Avatar.ArcadeControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ArcadeControlMode__activateAlternateMode", 
    "_ArcadeControlMode__getSpgAlternativeMode", 
    "_ArcadeControlMode__multiGunCollisions", 
    "_ArcadeControlMode__settingsCore", 
    "_setupCamera", 
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "onChangeControlModeByScroll", 
    "onMinimapClicked", 
    "postmortemCamParams", 
    "setForcedGuiControlMode", 
    "updateTargetedEnemiesForGuns"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._GunControlMode"
  ]
}

### Avatar.ArcadeControlMode._ArcadeControlMode__activateAlternateMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ArcadeControlMode"
}

### Avatar.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ArcadeControlMode"
}

### Avatar.ArcadeControlMode._setupCamera

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ArcadeControlMode"
}

### Avatar.ArcadeControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ArcadeControlMode"
}

### Avatar.ArcadeControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ArcadeControlMode"
}

### Avatar.ArcadeControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ArcadeControlMode"
}

### Avatar.ArcadeControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ArcadeControlMode"
}

### Avatar.ArcadeControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ArcadeControlMode"
}

### Avatar.ArcadeControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ArcadeControlMode"
}

### Avatar.ArcadeControlMode.onChangeControlModeByScroll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ArcadeControlMode"
}

### Avatar.ArcadeControlMode.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ArcadeControlMode"
}

### Avatar.ArcadeControlMode.postmortemCamParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.ArcadeControlMode"
}

### Avatar.ArcadeControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ArcadeControlMode"
}

### Avatar.ArcadeControlMode.updateTargetedEnemiesForGuns

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ArcadeControlMode"
}

### Avatar.Avatar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 293, 
  "attribute_names": [
    "_PlayerAvatar__applyTimeAndWeatherSettings", 
    "_PlayerAvatar__cancelWaitingForCharge", 
    "_PlayerAvatar__cantMoveCriticals", 
    "_PlayerAvatar__cantShootCriticals", 
    "_PlayerAvatar__clearTimedOutShooting", 
    "_PlayerAvatar__controlAnotherVehicleAfteraction", 
    "_PlayerAvatar__controlAnotherVehicleWait", 
    "_PlayerAvatar__couldToggleGUIVisibility", 
    "_PlayerAvatar__createFakeCameraMatrix", 
    "_PlayerAvatar__damageInfoCriticals", 
    "_PlayerAvatar__damageInfoDestructions", 
    "_PlayerAvatar__damageInfoHealings", 
    "_PlayerAvatar__damageInfoNoNotification", 
    "_PlayerAvatar__destroyGUI", 
    "_PlayerAvatar__doCmd", 
    "_PlayerAvatar__doSetForcedGuiControlMode", 
    "_PlayerAvatar__dumpVehicleState", 
    "_PlayerAvatar__dynamicObjectsCache", 
    "_PlayerAvatar__getAdditiveShotDispersionFactor", 
    "_PlayerAvatar__getBattleEventsAdditionalData", 
    "_PlayerAvatar__getDetailedVehicleDescriptor", 
    "_PlayerAvatar__getLeftTime", 
    "_PlayerAvatar__getRequestID", 
    "_PlayerAvatar__getSoundTypeForTracks", 
    "_PlayerAvatar__guiSetTargetInFocus", 
    "_PlayerAvatar__gunDamagedSound", 
    "_PlayerAvatar__initGUI", 
    "_PlayerAvatar__initGunRotator", 
    "_PlayerAvatar__isGuiCtrlModeMovingDisabled", 
    "_PlayerAvatar__isOwnBarrelUnderWater", 
    "_PlayerAvatar__isOwnVehicleSwitchingSiegeMode", 
    "_PlayerAvatar__makeScreenShot", 
    "_PlayerAvatar__onAction", 
    "_PlayerAvatar__onArenaPeriodChange", 
    "_PlayerAvatar__onArenaVehicleKilled", 
    "_PlayerAvatar__onInitStepCompleted", 
    "_PlayerAvatar__onSetOwnVehicleAuxPhysicsData", 
    "_PlayerAvatar__onSiegeStateUpdated", 
    "_PlayerAvatar__onStreamCompletePredef", 
    "_PlayerAvatar__onTimedOutCharge", 
    "_PlayerAvatar__onVehicleInfoAddedForStartVisual", 
    "_PlayerAvatar__onVehiclesListUpdatedForStartVisual", 
    "_PlayerAvatar__playOwnVehicleAutorotationSound", 
    "_PlayerAvatar__processVehicleAmmo", 
    "_PlayerAvatar__processVehicleEquipments", 
    "_PlayerAvatar__reloadGUI", 
    "_PlayerAvatar__reportClientStats", 
    "_PlayerAvatar__reportLag", 
    "_PlayerAvatar__setIsOnArena", 
    "_PlayerAvatar__showDamageIconAndPlaySound", 
    "_PlayerAvatar__showTimedOutShooting", 
    "_PlayerAvatar__startGUI", 
    "_PlayerAvatar__startVehicleVisual", 
    "_PlayerAvatar__startWaitingForCharge", 
    "_PlayerAvatar__startWaitingForShot", 
    "_PlayerAvatar__tryChargeCallback", 
    "_PlayerAvatar__tryShootCallback", 
    "_PlayerAvatar__updateConsumablesProcessors", 
    "_PlayerAvatar__updateCruiseControlPanel", 
    "_PlayerAvatar__updateVehicleSetting", 
    "_PlayerAvatar__updateVehicleStatus", 
    "_PlayerAvatar__verifyShooting", 
    "_PlayerAvatar__waitVehicleInfoForStartVisual", 
    "_chunk_destruction_lifecycle_v7", 
    "_doCmdInt", 
    "_doCmdInt2", 
    "_doCmdInt2Str", 
    "_doCmdInt3", 
    "_doCmdInt3Str", 
    "_doCmdInt4", 
    "_doCmdIntArr", 
    "_doCmdIntArrStrArr", 
    "_doCmdIntStr", 
    "_doCmdNoArgs", 
    "_doCmdStr", 
    "_doCmdStrArr", 
    "_mautorepair_original_on_enter_world", 
    "_mautorepair_original_on_leave_world", 
    "_mod_mring_xray50m_original_on_enter_world", 
    "_mod_mring_xray50m_original_on_leave_world", 
    "_mtvm_original_on_enter_world", 
    "_mtvm_original_on_leave_world", 
    "_update", 
    "_vegcam_original_enter", 
    "_vegcam_original_leave", 
    "activateGoodie", 
    "addBotToArena", 
    "addBotToArenaEx", 
    "addOrRemoveMarkerTo", 
    "aimingInfo", 
    "appLoader", 
    "autoAim", 
    "autoAimVehicle", 
    "banUnbanUser", 
    "battleEventsSummary", 
    "beforeSetupUpdate", 
    "bwProto", 
    "canMakeDualShot", 
    "cancelChargeCB", 
    "cancelShootingCB", 
    "cancelWaitingForShot", 
    "change_rank_xp", 
    "connectionMgr", 
    "consistentMatrices", 
    "controlAnotherVehicle", 
    "deviceStates", 
    "dropStopUntilFireMode", 
    "enableOwnVehicleAutorotation", 
    "enableServerAim", 
    "enemySPGHit", 
    "enemySPGShotSound", 
    "explodeProjectile", 
    "fireInVehicle", 
    "flGetAbilitiesProperties", 
    "followTeamID", 
    "getAttachedVehicleTurretMatrix", 
    "getForcedGuiControlModeFlags", 
    "getOwnVehicleHullAimingPitch", 
    "getOwnVehicleMatrix", 
    "getOwnVehiclePosition", 
    "getOwnVehicleShotDispersionAngle", 
    "getOwnVehicleSpeeds", 
    "getOwnVehicleStabilisedMatrix", 
    "getVehicleAttached", 
    "getVehicleDescriptor", 
    "guiSessionProvider", 
    "handleKey", 
    "handleKeyEvent", 
    "handleVehicleCollidedVehicle", 
    "hasBonusCap", 
    "hotReloadCGF", 
    "inCharge", 
    "initCompleted", 
    "initSpace", 
    "isDisableRespawnMode", 
    "isForcedGuiControlMode", 
    "isObserver", 
    "isOnArena", 
    "isOwnBarrelUnderWater", 
    "isPlayerInSquad", 
    "isSimulationSceneActive", 
    "isSynchronized", 
    "isVehicleAlive", 
    "isVehicleDrowning", 
    "isVehicleMoving", 
    "isVehicleOverturned", 
    "isVehiclesColorized", 
    "isWaitingForShot", 
    "killEngine", 
    "leaveArena", 
    "loadPrerequisites", 
    "lobbyContext", 
    "logBattleLoadingFinished", 
    "logXMPPEvents", 
    "magneticAutoAimTags", 
    "makeDefaultAvatarShotParams", 
    "makeDenunciation", 
    "makeVehicleMovementCommandByKeys", 
    "messenger_onActionByServer_chat2", 
    "modifyPlayerRelations", 
    "moveVehicle", 
    "moveVehicleByCurrentKeys", 
    "muteSounds", 
    "onAutoAimVehicleLost", 
    "onBattleEvents", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCmdResponse", 
    "onCmdResponseExt", 
    "onCollisionWithVehicle", 
    "onDynamicComponentCreated", 
    "onEnterWorld", 
    "onFrictionWithVehicle", 
    "onIGRTypeChanged", 
    "onKickedFromArena", 
    "onKickedFromServer", 
    "onLeaveWorld", 
    "onLockTarget", 
    "onLoginToCellFailed", 
    "onObservedByEnemy", 
    "onPrereqsLoaded", 
    "onRandomEvent", 
    "onRankUpdated", 
    "onRepairPointAction", 
    "onRoundFinished", 
    "onSightPointerEnemySpotted", 
    "onSightPointerInSectorChanged", 
    "onSightPointerVehicleDetected", 
    "onSpaceLoaded", 
    "onStreamComplete", 
    "onSwitchViewpoint", 
    "onTokenReceived", 
    "onUnitCallOk", 
    "onUnitError", 
    "onVehicleChanged", 
    "physicModeChanged", 
    "playSoundIfNotMuted", 
    "predictVehicleSetting", 
    "prerequisites", 
    "processInvitations", 
    "projectileMover", 
    "receiveAccountStats", 
    "receiveBattleResults", 
    "receiveEmptyBattleResults", 
    "receiveNotification", 
    "receivePhysicsDebugInfo", 
    "redrawVehicleOnRespawn", 
    "reload", 
    "reloadPlans", 
    "replenishAmmo", 
    "requestAccountStats", 
    "requestToken", 
    "resetVehicleAmmo", 
    "selectPlayer", 
    "setClientReady", 
    "setComponentsVisibility", 
    "setForcedGuiControlMode", 
    "setIsObserver", 
    "setPlayerReadyToBattle", 
    "setProjectilesPause", 
    "setUpdatedGoodiesSnapshot", 
    "setVehicleOverturned", 
    "set_isGunLocked", 
    "set_observableTeamID", 
    "set_ownVehicleAuxPhysicsData", 
    "set_ownVehicleGear", 
    "set_ownVehicleHullAimingPitchPacked", 
    "set_playerVehicleID", 
    "settingsCore", 
    "shoot", 
    "shootDualGun", 
    "showDevelopmentInfo", 
    "showOtherVehicleDamagedDevices", 
    "showOwnVehicleHitDirection", 
    "showShotResults", 
    "showTracer", 
    "showVehicleDamageInfo", 
    "showVehicleError", 
    "startResurrecting", 
    "startWaitingForShot", 
    "statsCollector", 
    "stopSetupSelection", 
    "stopTracer", 
    "storeClientCtx", 
    "syncVehicleAttrs", 
    "target", 
    "targetBlur", 
    "targetFocus", 
    "teleportVehicle", 
    "tuneupVehicle", 
    "tuneupVehiclePhysics", 
    "update", 
    "updateArena", 
    "updateAvatarPrivateStats", 
    "updateBurnoutUnavailable", 
    "updateBurnoutWarning", 
    "updateCarriedFlagPositions", 
    "updateDeathZoneWarningNotification

### Avatar.Avatar._PlayerAvatar__applyTimeAndWeatherSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__cancelWaitingForCharge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__clearTimedOutShooting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__controlAnotherVehicleAfteraction

- Kind: method
- Signature: (self, vehicleID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__controlAnotherVehicleWait

- Kind: method
- Signature: (self, vehicleID, callback, waitCallsLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__couldToggleGUIVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__createFakeCameraMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__destroyGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__doCmd

- Kind: method
- Signature: (self, doCmdMethod, cmd, callback, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__doSetForcedGuiControlMode

- Kind: method
- Signature: (self, value, enableAiming)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__dumpVehicleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__getAdditiveShotDispersionFactor

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__getBattleEventsAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__getDetailedVehicleDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__getLeftTime

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__getRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__getSoundTypeForTracks

- Kind: method
- Signature: (self, deviceName, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__guiSetTargetInFocus

- Kind: method
- Signature: (self, entity, isFocused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__gunDamagedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__initGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__initGunRotator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__isGuiCtrlModeMovingDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__isOwnBarrelUnderWater

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__makeScreenShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__onAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__onArenaPeriodChange

- Kind: method
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__onArenaVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__onInitStepCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__onSiegeStateUpdated

- Kind: method
- Signature: (self, vehicleID, newState, timeToNextState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__onTimedOutCharge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__onVehicleInfoAddedForStartVisual

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__playOwnVehicleAutorotationSound

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__processVehicleAmmo

- Kind: method
- Signature: (self, vehicleID, compactDescr, quantity, quantityInClip, _, __, ___)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__processVehicleEquipments

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__reloadGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__reportClientStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__reportLag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__setIsOnArena

- Kind: method
- Signature: (self, onArena)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__showDamageIconAndPlaySound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__showTimedOutShooting

- Kind: method
- Signature: (self, shotParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__startGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__startWaitingForCharge

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__startWaitingForShot

- Kind: method
- Signature: (self, shotParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__tryChargeCallback

- Kind: method
- Signature: (self, chargeActionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__tryShootCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__updateCruiseControlPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__updateVehicleSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__updateVehicleStatus

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__verifyShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._PlayerAvatar__waitVehicleInfoForStartVisual

- Kind: method
- Signature: (self, vehicle, resetControllers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._doCmdInt

- Kind: method
- Signature: (self, cmd, int1, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._doCmdInt2

- Kind: method
- Signature: (self, cmd, int1, int2, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._doCmdInt2Str

- Kind: method
- Signature: (self, cmd, int1, int2, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._doCmdInt3

- Kind: method
- Signature: (self, cmd, int1, int2, int3, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._doCmdInt3Str

- Kind: method
- Signature: (self, cmd, int1, int2, int3, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._doCmdInt4

- Kind: method
- Signature: (self, cmd, int1, int2, int3, int4, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._doCmdIntArr

- Kind: method
- Signature: (self, cmd, arr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._doCmdIntArrStrArr

- Kind: method
- Signature: (self, cmd, intArr, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._doCmdIntStr

- Kind: method
- Signature: (self, cmd, int1, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._doCmdNoArgs

- Kind: method
- Signature: (self, cmd, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._doCmdStr

- Kind: method
- Signature: (self, cmd, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._doCmdStrArr

- Kind: method
- Signature: (self, cmd, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._mautorepair_original_on_enter_world

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._mautorepair_original_on_leave_world

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._mod_mring_xray50m_original_on_enter_world

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._mod_mring_xray50m_original_on_leave_world

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._mtvm_original_on_enter_world

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._mtvm_original_on_leave_world

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._vegcam_original_enter

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar._vegcam_original_leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.activateGoodie

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.addBotToArena

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.addBotToArenaEx

- Kind: method
- Signature: (self, vehicleTypeName, team, *moduleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.addOrRemoveMarkerTo

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.aimingInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.autoAim

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.autoAimVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.banUnbanUser

- Kind: method
- Signature: (self, accountDBID, restrType, banPeriod, reason, isBan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.battleEventsSummary

- Kind: method
- Signature: (self, summary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.beforeSetupUpdate

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.canMakeDualShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.cancelChargeCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.cancelShootingCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.cancelWaitingForShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.change_rank_xp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.consistentMatrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.controlAnotherVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.deviceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.dropStopUntilFireMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.enableOwnVehicleAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.enableServerAim

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.enemySPGHit

- Kind: method
- Signature: (self, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.enemySPGShotSound

- Kind: method
- Signature: (self, shooterPosition, targetPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.explodeProjectile

- Kind: method
- Signature: (self, shotID, effectsIndex, prefabEffIndex, effectMaterialIndex, shellTypeIdx, shellCaliber, endPoint, velocityDir, speed, damagedDestructibles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.fireInVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.flGetAbilitiesProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.followTeamID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.getAttachedVehicleTurretMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.getForcedGuiControlModeFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.getOwnVehicleHullAimingPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.getOwnVehicleMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.getOwnVehiclePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.getOwnVehicleShotDispersionAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.getOwnVehicleSpeeds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.getOwnVehicleStabilisedMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.getVehicleAttached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.getVehicleDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.handleVehicleCollidedVehicle

- Kind: method
- Signature: (self, vehA, vehB, hitPt, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.hasBonusCap

- Kind: method
- Signature: (self, bonusCap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.hotReloadCGF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.inCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.initCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.initSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.isDisableRespawnMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.isForcedGuiControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.isObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.isOnArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.isOwnBarrelUnderWater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.isPlayerInSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.isSimulationSceneActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.isSynchronized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.isVehicleAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.isVehicleDrowning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.isVehicleMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.isVehicleOverturned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.isVehiclesColorized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.isWaitingForShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.killEngine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.leaveArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.loadPrerequisites

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.logBattleLoadingFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.logXMPPEvents

- Kind: method
- Signature: (self, intArr, strArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.magneticAutoAimTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.makeDefaultAvatarShotParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.makeDenunciation

- Kind: method
- Signature: (self, violatorID, topicID, violatorKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.makeVehicleMovementCommandByKeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.messenger_onActionByServer_chat2

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.modifyPlayerRelations

- Kind: method
- Signature: (self, targetVehicleID, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.moveVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.moveVehicleByCurrentKeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.muteSounds

- Kind: method
- Signature: (self, newMuteSounds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onAutoAimVehicleLost

- Kind: method
- Signature: (self, lossReasonFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onBattleEvents

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onCmdResponse

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onCmdResponseExt

- Kind: method
- Signature: (self, requestID, resultID, errorStr, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onCollisionWithVehicle

- Kind: method
- Signature: (self, point, energy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onFrictionWithVehicle

- Kind: method
- Signature: (self, otherID, frictionPoint, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onIGRTypeChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onKickedFromArena

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onLockTarget

- Kind: method
- Signature: (self, state, playVoiceNotifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onLoginToCellFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onObservedByEnemy

- Kind: method
- Signature: (self, vehicleID, detectionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onPrereqsLoaded

- Kind: method
- Signature: (self, resNames, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onRandomEvent

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onRankUpdated

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onRepairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onRoundFinished

- Kind: method
- Signature: (self, winnerTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onSightPointerEnemySpotted

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onSightPointerInSectorChanged

- Kind: method
- Signature: (self, isScanning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onSightPointerVehicleDetected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onSpaceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onStreamComplete

- Kind: method
- Signature: (self, streamID, desc, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onUnitCallOk

- Kind: method
- Signature: (self, requestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onUnitError

- Kind: method
- Signature: (self, requestID, curUnitMgrID, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.physicModeChanged

- Kind: method
- Signature: (self, newMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.playSoundIfNotMuted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.predictVehicleSetting

- Kind: method
- Signature: (self, vehicleID, code, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.processInvitations

- Kind: method
- Signature: (self, invitations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.projectileMover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.receiveAccountStats

- Kind: method
- Signature: (self, requestID, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.receiveBattleResults

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.receiveEmptyBattleResults

- Kind: method
- Signature: (self, _isSuccess, _data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.receiveNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.receivePhysicsDebugInfo

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.redrawVehicleOnRespawn

- Kind: method
- Signature: (self, vehicleID, newVehCompactDescr, newVehOutfitCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.reloadPlans

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.replenishAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.requestAccountStats

- Kind: method
- Signature: (self, names, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.requestToken

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.resetVehicleAmmo

- Kind: method
- Signature: (self, oldCompactDescr, newCompactDescr, quantity, stage, timeRemaining, totalTime, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.selectPlayer

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.setClientReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.setComponentsVisibility

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.setForcedGuiControlMode

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.setIsObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.setPlayerReadyToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.setProjectilesPause

- Kind: method
- Signature: (self, isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.setUpdatedGoodiesSnapshot

- Kind: method
- Signature: (self, updatedSnapshot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.setVehicleOverturned

- Kind: method
- Signature: (self, isOverturned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.set_isGunLocked

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.set_observableTeamID

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.set_ownVehicleAuxPhysicsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.set_ownVehicleGear

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.set_ownVehicleHullAimingPitchPacked

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.set_playerVehicleID

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.shoot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.shootDualGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.showDevelopmentInfo

- Kind: method
- Signature: (self, code, arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.showOtherVehicleDamagedDevices

- Kind: method
- Signature: (self, vehicleID, damagedExtras, destroyedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.showOwnVehicleHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, crits, isBlocked, isShellHE, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.showShotResults

- Kind: method
- Signature: (self, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.showTracer

- Kind: method
- Signature: (self, shooterID, shotID, isRicochet, effectsIndex, prefabEffIndex, shellTypeIdx, shellCaliber, refStartPoint, velocity, gravity, maxShotDist, gunIndex, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.showVehicleDamageInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.showVehicleError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.startResurrecting

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.startWaitingForShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.stopSetupSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.stopTracer

- Kind: method
- Signature: (self, shotID, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.storeClientCtx

- Kind: method
- Signature: (self, clientCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.syncVehicleAttrs

- Kind: method
- Signature: (self, vehicleID, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.targetBlur

- Kind: method
- Signature: (self, prevEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.targetFocus

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.teleportVehicle

- Kind: method
- Signature: (self, position, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.tuneupVehicle

- Kind: method
- Signature: (self, jsonStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.tuneupVehiclePhysics

- Kind: method
- Signature: (self, jsonStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.update

- Kind: method
- Signature: (self, pickledDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateArena

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateBurnoutUnavailable

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateBurnoutWarning

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateCarriedFlagPositions

- Kind: method
- Signature: (self, flagIDs, positions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateDeathZoneWarningNotification

- Kind: method
- Signature: (self, enable, playerEntering, strikeTime, waveDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateDestroyedDevicesIsRepairing

- Kind: method
- Signature: (self, vehicleID, extraIndex, progress, timeLeft, repairMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateDrownLevel

- Kind: method
- Signature: (self, vehicleID, level, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateDualGunState

- Kind: method
- Signature: (self, vehicleID, activeGun, gunStates, cooldownTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateDualGunStatus

- Kind: method
- Signature: (self, vehicleID, status, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateGunMarker

- Kind: method
- Signature: (self, vehicleID, shotPos, shotVec, dispersionAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateIsOtherVehicleDamagedDevicesVisible

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateMultiGunCollisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateOverturnLevel

- Kind: method
- Signature: (self, vehicleID, level, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updatePersonalDeathZoneWarningNotification

- Kind: method
- Signature: (self, visible, strikeDelay, launchTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateQuestProgress

- Kind: method
- Signature: (self, questID, progressesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateResourceAmount

- Kind: method
- Signature: (self, resourcePointID, newAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateSiegeStateStatus

- Kind: method
- Signature: (self, vehicleID, status, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateTargetVehicleID

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateTargetingInfo

- Kind: method
- Signature: (self, entityId, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed, shotDispMultiplierFactor, gunShotDispersionFactorsTurretRotation, chassisShotDispersionFactorsMovement, chassisShotDispersionFactorsRotation, gunShotDispersionFactorsAfterShot, aimingTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateVehicleAmmo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateVehicleAmmoStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateVehicleClipReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateVehicleDeathZoneTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateVehicleDestroyTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateVehicleGunReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, health, deathReasonID, isCrewActive, isRespawn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateVehicleOptionalDeviceStatus

- Kind: method
- Signature: (self, vehicleID, deviceID, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, vehicleID, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateVehicleSetting

- Kind: method
- Signature: (self, vehicleID, code, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.updateVehicleSettings

- Kind: method
- Signature: (self, vehicleSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.userSeesWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.vehicle_onAppearanceReady

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.vehicle_onLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.verifyShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.Avatar.waitForPlayerChoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.Avatar"
}

### Avatar.AvatarChatKeyHandling

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "_AvatarChatKeyHandling__activateHandling", 
    "_AvatarChatKeyHandling__createMatrix", 
    "_AvatarChatKeyHandling__deactivateHandling", 
    "_AvatarChatKeyHandling__drawDebugOutput", 
    "_AvatarChatKeyHandling__enableVoices", 
    "_AvatarChatKeyHandling__getAdvancedChatCommandData", 
    "_AvatarChatKeyHandling__getBaseMatrixProvider", 
    "_AvatarChatKeyHandling__getBasePosition", 
    "_AvatarChatKeyHandling__getControlPointPosition", 
    "_AvatarChatKeyHandling__getHQMatrixProvider", 
    "_AvatarChatKeyHandling__getLocationMarkerMatrixProvider", 
    "_AvatarChatKeyHandling__getMatrixProvider", 
    "_AvatarChatKeyHandling__getObjectivePosition", 
    "_AvatarChatKeyHandling__getOriginalCommandID", 
    "_AvatarChatKeyHandling__getSectorBasePosition", 
    "_AvatarChatKeyHandling__getTargetMatrixProvider", 
    "_AvatarChatKeyHandling__getVehicleIDByCmd", 
    "_AvatarChatKeyHandling__getVehicleIDForCmdSender", 
    "_AvatarChatKeyHandling__getVehicleMatrixProvider", 
    "_AvatarChatKeyHandling__isBattleRoyaleSolo", 
    "_AvatarChatKeyHandling__isEpicBattleOverviewMapScreenVisible", 
    "_AvatarChatKeyHandling__onBattleCommunicationChanged", 
    "_AvatarChatKeyHandling__onCommandReceived", 
    "_AvatarChatKeyHandling__onCommandReceivedAttentionToPositionReply", 
    "_AvatarChatKeyHandling__onCommandReceivedCancelReply", 
    "_AvatarChatKeyHandling__onCommandReceivedCommendation", 
    "_AvatarChatKeyHandling__onCommandReceivedReply", 
    "_AvatarChatKeyHandling__onCommandReceivedSupportingAlly", 
    "_AvatarChatKeyHandling__onPrivateVoiceOverBlockedReset", 
    "_AvatarChatKeyHandling__onReplyFeedbackReceived", 
    "_AvatarChatKeyHandling__onStaticMarkerAdded", 
    "_AvatarChatKeyHandling__playSoundNotification", 
    "_AvatarChatKeyHandling__playSoundNotificationOnCommandReceived", 
    "_AvatarChatKeyHandling__resetDebugOutput", 
    "_AvatarChatKeyHandling__switchSoundFXTo", 
    "battleCommunications", 
    "handleKey", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "setKeyHandling"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__activateHandling

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__createMatrix

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__deactivateHandling

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__drawDebugOutput

- Kind: method
- Signature: (self, matrixProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__enableVoices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getAdvancedChatCommandData

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getBaseMatrixProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getBasePosition

- Kind: method
- Signature: (self, teamId, baseId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getControlPointPosition

- Kind: method
- Signature: (self, objectID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getHQMatrixProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getLocationMarkerMatrixProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getMatrixProvider

- Kind: method
- Signature: (self, cmd, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getObjectivePosition

- Kind: method
- Signature: (self, objectID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getOriginalCommandID

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getSectorBasePosition

- Kind: method
- Signature: (self, baseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getTargetMatrixProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleIDByCmd

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleIDForCmdSender

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleMatrixProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__isBattleRoyaleSolo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__isEpicBattleOverviewMapScreenVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onBattleCommunicationChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceived

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedAttentionToPositionReply

- Kind: method
- Signature: (self, replyToActionName, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedCancelReply

- Kind: method
- Signature: (self, commandName, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedCommendation

- Kind: method
- Signature: (self, commandName, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedReply

- Kind: method
- Signature: (self, commandName, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedSupportingAlly

- Kind: method
- Signature: (self, commandName, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onPrivateVoiceOverBlockedReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onReplyFeedbackReceived

- Kind: method
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onStaticMarkerAdded

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__playSoundNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__playSoundNotificationOnCommandReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__resetDebugOutput

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__switchSoundFXTo

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarChatKeyHandling.setKeyHandling

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarChatKeyHandling"
}

### Avatar.AvatarEpicData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_AvatarEpicData__playSound", 
    "_AvatarEpicData__sendGlobalChatCmdIfPossible", 
    "enableFrontLineDevInfo", 
    "enteringProtectionZone", 
    "frontLineInformationUpdate", 
    "handleKey", 
    "leavingProtectionZone", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCrewRoleFactorAndRankUpdate", 
    "onDestructibleDestroyed", 
    "onRandomReserveOffer", 
    "onRankUpdate", 
    "onSectorBaseAction", 
    "onSectorShooting", 
    "onStepRepairPointAction", 
    "onXPUpdated", 
    "protectionZoneShooting", 
    "showDestructibleShotResults", 
    "syncPurchasedAbilities", 
    "toggleFrontLineDevInfo", 
    "welcomeToSector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.AvatarEpicData._AvatarEpicData__playSound

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData._AvatarEpicData__sendGlobalChatCmdIfPossible

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.enableFrontLineDevInfo

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.enteringProtectionZone

- Kind: method
- Signature: (self, zoneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.frontLineInformationUpdate

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.leavingProtectionZone

- Kind: method
- Signature: (self, zoneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.onCrewRoleFactorAndRankUpdate

- Kind: method
- Signature: (self, newFactor, allyVehID, allyNewRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.onDestructibleDestroyed

- Kind: method
- Signature: (self, destructibleEntityID, shooterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.onRandomReserveOffer

- Kind: method
- Signature: (self, offer, level, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.onRankUpdate

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.onSectorBaseAction

- Kind: method
- Signature: (self, sectorBaseID, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.onSectorShooting

- Kind: method
- Signature: (self, sectorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.onStepRepairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime, pointsHealed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.onXPUpdated

- Kind: method
- Signature: (self, xpValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.protectionZoneShooting

- Kind: method
- Signature: (self, zoneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.showDestructibleShotResults

- Kind: method
- Signature: (self, destructibleEntityID, hitFlagsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.syncPurchasedAbilities

- Kind: method
- Signature: (self, purchasedAbilities)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.toggleFrontLineDevInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarEpicData.welcomeToSector

- Kind: method
- Signature: (self, sectorID, groupID, groupState, goodGroup, actionTime, actionDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarEpicData"
}

### Avatar.AvatarObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_AvatarObserver__applyObserverModeChange", 
    "_AvatarObserver__getFPVControlMode", 
    "_AvatarObserver__resetFPVModeSwitching", 
    "_AvatarObserver__resetHighlightProperties", 
    "_AvatarObserver__setObserverFPVControlMode", 
    "_AvatarObserver__switchToObservedControlMode", 
    "clearObservedVehicleID", 
    "getObservedVehicleID", 
    "getObservedVehicleMatrix", 
    "getObservedVehicleStabilisedMatrix", 
    "getObservedVehicleTurretMatrix", 
    "getVehicleDescriptor", 
    "handleKey", 
    "isBecomeObserverAfterDeath", 
    "isFPVModeSwitching", 
    "isFollowWinner", 
    "observedVehicleData", 
    "observedVehicleID", 
    "observerSeesAll", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onEnterWorld", 
    "onVehicleChanged", 
    "setRemoteCamera", 
    "set_isObserverFPV", 
    "set_remoteCamera", 
    "switchObserverFPV", 
    "updateObservedVehicleData", 
    "vehicle_onAppearanceReady"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### Avatar.AvatarObserver._AvatarObserver__applyObserverModeChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver._AvatarObserver__getFPVControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver._AvatarObserver__resetFPVModeSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver._AvatarObserver__resetHighlightProperties

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver._AvatarObserver__setObserverFPVControlMode

- Kind: method
- Signature: (self, observerFPVControlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver._AvatarObserver__switchToObservedControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.clearObservedVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.getObservedVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.getObservedVehicleMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.getObservedVehicleStabilisedMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.getObservedVehicleTurretMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.getVehicleDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.isBecomeObserverAfterDeath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.isFPVModeSwitching

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.isFollowWinner

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.observedVehicleData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.observedVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.observerSeesAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.onEnterWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.setRemoteCamera

- Kind: method
- Signature: (self, remoteCamera)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.set_isObserverFPV

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.set_remoteCamera

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.switchObserverFPV

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.updateObservedVehicleData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarObserver.vehicle_onAppearanceReady

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarObserver"
}

### Avatar.AvatarPostmortemComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_AvatarPostmortemComponent__applyPostMortemSettings", 
    "_AvatarPostmortemComponent__onSettingsSyncCompleted", 
    "_AvatarPostmortemComponent__setGameMode", 
    "_guiSessionProvider", 
    "_lobbyContext", 
    "deadOnReconnection", 
    "destroy", 
    "getNextControlMode", 
    "handleKey", 
    "isPostmortemFeatureEnabled", 
    "isPostmortemModificationActive", 
    "isSimpleDeathCam", 
    "onBecomeNonPlayer", 
    "onBecomePlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.AvatarPostmortemComponent._AvatarPostmortemComponent__applyPostMortemSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarPostmortemComponent"
}

### Avatar.AvatarPostmortemComponent._AvatarPostmortemComponent__onSettingsSyncCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarPostmortemComponent"
}

### Avatar.AvatarPostmortemComponent._AvatarPostmortemComponent__setGameMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarPostmortemComponent"
}

### Avatar.AvatarPostmortemComponent.deadOnReconnection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Avatar.AvatarPostmortemComponent"
}

### Avatar.AvatarPostmortemComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarPostmortemComponent"
}

### Avatar.AvatarPostmortemComponent.getNextControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarPostmortemComponent"
}

### Avatar.AvatarPostmortemComponent.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarPostmortemComponent"
}

### Avatar.AvatarPostmortemComponent.isPostmortemFeatureEnabled

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarPostmortemComponent"
}

### Avatar.AvatarPostmortemComponent.isPostmortemModificationActive

- Kind: method
- Signature: (self, feature, constraint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarPostmortemComponent"
}

### Avatar.AvatarPostmortemComponent.isSimpleDeathCam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarPostmortemComponent"
}

### Avatar.AvatarPostmortemComponent.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarPostmortemComponent"
}

### Avatar.AvatarPostmortemComponent.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarPostmortemComponent"
}

### Avatar.AvatarRecoveryMechanic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_AvatarRecoveryMechanic__checkKey", 
    "_AvatarRecoveryMechanic__currentRevcoveryState", 
    "getLastRecoveryArgs", 
    "handleKey", 
    "notifyCancelled", 
    "notifyCannotStartRecovering", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "updateState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.AvatarRecoveryMechanic._AvatarRecoveryMechanic__checkKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarRecoveryMechanic"
}

### Avatar.AvatarRecoveryMechanic._AvatarRecoveryMechanic__currentRevcoveryState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarRecoveryMechanic"
}

### Avatar.AvatarRecoveryMechanic.getLastRecoveryArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarRecoveryMechanic"
}

### Avatar.AvatarRecoveryMechanic.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarRecoveryMechanic"
}

### Avatar.AvatarRecoveryMechanic.notifyCancelled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarRecoveryMechanic"
}

### Avatar.AvatarRecoveryMechanic.notifyCannotStartRecovering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarRecoveryMechanic"
}

### Avatar.AvatarRecoveryMechanic.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarRecoveryMechanic"
}

### Avatar.AvatarRecoveryMechanic.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarRecoveryMechanic"
}

### Avatar.AvatarRecoveryMechanic.updateState

- Kind: method
- Signature: (self, activated, state, timerDuration, endOfTimer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.AvatarRecoveryMechanic"
}

### Avatar.BATTLE_VIEW_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 133, 
  "attribute_names": [
    "ACCURACY_DECORATIVE_CROSSHAIR", 
    "AUTORELOADER_SURGE_WIDGET", 
    "AUXILIARY_ROCKET_LAUNCHER_WIDGET", 
    "BATTLE_DAMAGE_LOG_PANEL", 
    "BATTLE_END_WARNING_PANEL", 
    "BATTLE_HINT", 
    "BATTLE_LEVEL_PANEL", 
    "BATTLE_LOADING", 
    "BATTLE_MESSENGER", 
    "BATTLE_NOTIFIER", 
    "BATTLE_ROYALE_WINNER_CONGRATS", 
    "BATTLE_STATISTIC_DATA_CONTROLLER", 
    "BATTLE_TEAM_PANEL", 
    "BATTLE_TIMER", 
    "BATTLE_VEHICLE_CONFIGURATOR", 
    "BATTLE_VEH_MODULES_CONFIGURATOR_CMP", 
    "BR_PLAYER_STATS_IN_BATTLE", 
    "BR_RESPAWN_MESSAGE_PANEL", 
    "BR_SELECT_RESPAWN", 
    "BR_SHAMROCK_COLLECT", 
    "BR_SHAMROCK_CONTROLLER", 
    "BR_SHAMROCK_SIDEBAR", 
    "BR_TIMERS_PANEL", 
    "BUSTLE_FEED_WIDGET", 
    "CALLOUT_PANEL", 
    "CHARGEABLE_BURST_WIDGET", 
    "CHARGE_SHOT_WIDGET", 
    "COMP7_BANS_PROGRESS_WIDGET", 
    "COMP7_BANS_WIDGET", 
    "COMP7_SIXTH_SENSE_INDICATOR", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_TANK_CAROUSEL_FILTER_POPOVER", 
    "CONCENTRATION_DECORATIVE_CROSSHAIR", 
    "CONCENTRATION_WIDGET", 
    "CONSUMABLES_PANEL", 
    "CORRODING_SHOT_INDICATOR", 
    "CROSSHAIR_PANEL", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_INFO_PANEL", 
    "DAMAGE_PANEL", 
    "DEATH_CAM_HUD", 
    "DEBUG_PANEL", 
    "DECORATIVE_CROSSHAIR_PANEL", 
    "DUAL_GUN_PANEL", 
    "EVENT_BUFFS_PANEL", 
    "EVENT_DESTROY_TIMERS_PANEL", 
    "EVENT_OBJECTIVES", 
    "EVENT_POINT_COUNTER", 
    "EVENT_POSTMORTEM_PANEL", 
    "EVENT_STATS", 
    "EVENT_TIMER", 
    "FLAG_NOTIFICATION", 
    "FRAG_CORRELATION_BAR", 
    "FRAG_PANEL", 
    "FULLSCREEN_MAP", 
    "FULL_STATS", 
    "FURY_DECORATIVE_CROSSHAIR", 
    "GAME_MESSAGES_PANEL", 
    "GRINCH_HUD", 
    "HELP_DETAILED", 
    "HINT_PANEL", 
    "HIT_DIRECTION", 
    "KILL_CAM_SOUND_PLAYER", 
    "LOW_CHARGE_SHOT_WIDGET", 
    "MAPS_TRAINING_GOALS", 
    "MAP_INFO_TIP", 
    "MARKERS_2D", 
    "MINIMAP", 
    "NEWBIE_HINT", 
    "OVERHEAT_DECORATIVE_CROSSHAIR", 
    "PENETRATION_PANEL", 
    "PERSONAL_RESERVES_TAB", 
    "PIERCING_DEBUG_PANEL", 
    "PILLBOX_SIEGE_DECORATIVE_CROSSHAIR", 
    "PILLBOX_SIEGE_WIDGET", 
    "PLAYERS_PANEL", 
    "PLAYERS_PANEL_EVENT", 
    "PLAYER_MESSAGES", 
    "POINT_OF_INTEREST_NOTIFICATIONS_PANEL", 
    "POSTMORTEM_INFO_PAGE", 
    "POSTMORTEM_PANEL", 
    "POWER_WIDGET", 
    "PREBATTLE_AMMUNITION_PANEL", 
    "PREBATTLE_TIMER", 
    "PREDICTION_INDICATOR", 
    "PROPELLANT_GUN_WIDGET", 
    "PVE_PLAYER_LIVES", 
    "PVE_PRIMARY_OBJECTIVE", 
    "PVE_PROGRESS_COUNTER", 
    "PVE_SECONDARY_OBJECTIVES", 
    "QUEST_PROGRESS_TOP_VIEW", 
    "RADAR_BUTTON", 
    "RADIAL_MENU", 
    "RECHARGEABLE_NITRO_WIDGET", 
    "REPAIR_POINT_TIMER", 
    "REPORT_BUG", 
    "RIBBONS_PANEL", 
    "ROCKET_ACCELERATOR_INDICATOR", 
    "ROLE_DESCRIPTION", 
    "SHELL_CALIBRATION_WIDGET", 
    "SHELL_PARAMS_SWITCHER_WIDGET", 
    "SIEGE_MODE_INDICATOR", 
    "SIGHT_POINTER_SPOTTED_INDICATOR", 
    "SIGHT_POINTER_UNDER_SCANNING_INDICATOR", 
    "SIGHT_POINTER_WIDGET", 
    "SITUATION_INDICATORS", 
    "SIXTH_SENSE", 
    "SPECTATOR_VIEW", 
    "SPEC_BOOST_MODE_WIDGET", 
    "STAGED_JET_BOOSTERS_WIDGET", 
    "STANCE_DANCE_WIDGET_FIGHT", 
    "STANCE_DANCE_WIDGET_TURBO", 
    "STATIONARY_RELOAD_WIDGET", 
    "STATUS_NOTIFICATIONS_PANEL", 
    "SUPPORT_WEAPON", 
    "TAB_CONTENT", 
    "TARGET_DESIGNATOR_UNSPOTTED_MARKER", 
    "TARGET_DESIGNATOR_WIDGET", 
    "TEAM_BASES_PANEL", 
    "TEMPERATURE_GUN_HEAT_ZONES_WIDGET", 
    "TEMPERATURE_GUN_OVERHEAT_DECORATIVE_CROSSHAIR", 
    "TEMPERATURE_GUN_OVERHEAT_WIDGET", 
    "TIMERS_PANEL", 
    "UPGRADE_PANEL", 
    "VEHICLE_ERROR_MESSAGES", 
    "VEHICLE_MECHANICS_PANELS", 
    "VEHICLE_MESSAGES", 
    "WHEELED_DASH_WIDGET", 
    "WIDGETS_PANEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.BattleModifiers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_BattleModifiers__domain", 
    "_BattleModifiers__id", 
    "_BattleModifiers__makeId", 
    "_BattleModifiers__modifiers", 
    "_BattleModifiers__scope", 
    "_initFromConfig", 
    "_initFromDescr", 
    "clearConstantsModifications", 
    "clearVehicleModifications", 
    "descr", 
    "domain", 
    "get", 
    "getConstantsModification", 
    "getConstantsOriginal", 
    "getVehicleModification", 
    "getVsePlansByAspect", 
    "haveDomain", 
    "haveScope", 
    "id", 
    "retrieveDescr", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable", 
    "battle_modifiers_common.battle_modifiers.BattleModifiers"
  ]
}

### Avatar.BattleModifiers._BattleModifiers__makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleModifiers._initFromConfig

- Kind: method
- Signature: (self, config, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleModifiers._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleModifiers.clearConstantsModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleModifiers.clearVehicleModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleModifiers.descr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleModifiers.domain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleModifiers.get

- Kind: method
- Signature: (self, paramId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleModifiers.getConstantsModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleModifiers.getConstantsOriginal

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleModifiers.getVehicleModification

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleModifiers.getVsePlansByAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleModifiers.haveDomain

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleModifiers.haveScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleModifiers.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleModifiers.retrieveDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleModifiers.scope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleModifiers"
}

### Avatar.BattleParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 114, 
  "attribute_names": [
    "AIMING_TIME", 
    "ALL", 
    "AMMO_BAY_HEALTH", 
    "ARMOR_DAMAGE_FIRST", 
    "ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_FIRST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_CONE_ANGLE", 
    "ARMOR_SPALLS_DAMAGE_ABSORPTION", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_FIRST", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_LAST", 
    "ARMOR_SPALLS_IMPACT_RADIUS", 
    "AUTORELOAD_TIME", 
    "AUTO_SHOOT_DISPERSION_PER_SHOT", 
    "AUTO_SHOOT_MAX_SHOT_DISPERSION_FACTOR", 
    "BATTLE_LENGTH", 
    "BK_MAX_SPEED", 
    "BONUS_CAPS_OVERRIDES", 
    "BURST_INTERVAL", 
    "CALIBER_TO_EXPLOSION_RADIUS", 
    "CHANGE_SHELL_TYPE", 
    "CHASSIS_DECALS", 
    "CHASSIS_HEALTH", 
    "CLIP_INTERVAL", 
    "CRYSTAL_REWARDS", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DAMAGE_RANDOMIZATION", 
    "DAMAGE_RANDOMIZATION_TYPE", 
    "DESTRUCTION_EFFECT", 
    "DEVICE_DAMAGE_FIRST", 
    "DEVICE_DAMAGE_LAST", 
    "DIRT_RELEASE_RATE", 
    "DISP_FACTOR_AFTER_SHOT", 
    "DISP_FACTOR_CHASSIS_MOVEMENT", 
    "DISP_FACTOR_CHASSIS_ROTATION", 
    "DISP_FACTOR_TURRET_ROTATION", 
    "DISP_FACTOR_WHILE_GUN_DAMAGED", 
    "DIVING_DESTRUCTION_DELAY", 
    "DYNAMIC", 
    "ENGINE_FIRE_FACTOR", 
    "ENGINE_HEALTH", 
    "ENGINE_POWER", 
    "ENGINE_SOUNDS", 
    "ENV_CHASSIS_DAMAGE", 
    "ENV_HULL_DAMAGE", 
    "ENV_MODULE_DAMAGE_CHANCE", 
    "ENV_TANKMAN_DAMAGE_CHANCE", 
    "EQUIPMENT_COOLDOWN", 
    "EXHAUST_EFFECTS", 
    "FAKE_MODIFIER", 
    "FORCED_RELOAD_TIME", 
    "FUEL_TANK_HEALTH", 
    "FULL_DESTRUCTION_EFFECT", 
    "FWD_FRICTION", 
    "FW_MAX_SPEED", 
    "GOLD_RESERVE_GAINS", 
    "GRAVITY_FACTOR", 
    "GUN_EFFECTS", 
    "GUN_HEALTH", 
    "GUN_MAIN_PREFAB", 
    "GUN_PREFAB_EFFECTS", 
    "GUN_ROTATION_SPEED", 
    "INVISIBILITY_FACTOR_AT_SHOT", 
    "INVISIBILITY_ON_MOVE", 
    "INVISIBILITY_ON_STILL", 
    "MAX_DIRT", 
    "MODE_CREDITS_FACTOR", 
    "NORMALIZATION_ANGLE", 
    "PIERCING_POWER_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_LAST", 
    "PIERCING_POWER_LAST", 
    "PIERCING_POWER_RANDOMIZATION", 
    "PIERCING_POWER_RANDOMIZATION_TYPE", 
    "POSTMORTEM_OVERRIDES", 
    "RADIO_DISTANCE", 
    "RELOAD_TIME", 
    "REPAIR_SPEED", 
    "RICOCHET_ANGLE", 
    "ROOT_PREFABS_MECHANIC_EFFECTS", 
    "ROTATION_SPEED_ON_MOVE", 
    "ROTATION_SPEED_ON_STILL", 
    "SHELL_GRAVITY", 
    "SHELL_SPEED", 
    "SHELL_STUN", 
    "SHOT_DISPERSION_RADIUS", 
    "SHOT_EFFECTS", 
    "SHOT_PREFAB_EFFECTS", 
    "SIDE_FRICTION", 
    "SOUND_NOTIFICATIONS", 
    "STUN_FACTOR_ENGINE_POWER", 
    "STUN_FACTOR_MAX_SPEED", 
    "STUN_FACTOR_TURRET_TRAVERSE", 
    "STUN_FACTOR_VEHICLE_ROTATION_SPEED", 
    "SURVEYING_DEVICE_HEALTH", 
    "TURRET_PRESSURE_DAMAGE", 
    "TURRET_RAMMING_DAMAGE", 
    "TURRET_ROTATION_SPEED", 
    "TURRET_ROTATOR_HEALTH", 
    "TWIN_GUN_RELOAD_TIME", 
    "VEHICLE_AOI_RADIUS", 
    "VEHICLE_HEALTH", 
    "VEHICLE_PRESSURE_DAMAGE", 
    "VEHICLE_RAMMING_DAMAGE", 
    "VISION_MAX_RADIUS", 
    "VISION_MIN_RADIUS", 
    "VISION_RADIUS", 
    "VISION_TIME", 
    "VSE_MODIFIER"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### Avatar.BattleSessionSetup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "arenaDP", 
    "arenaEntity", 
    "arenaVisitor", 
    "avatar", 
    "battleCtx", 
    "clear", 
    "gasAttackMgr", 
    "isReplayPlaying", 
    "isReplayRecording", 
    "registerArenaCtrl", 
    "registerViewComponentsCtrl", 
    "replayCtrl", 
    "sessionProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.BattleSessionSetup.arenaDP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.BattleSessionSetup"
}

### Avatar.BattleSessionSetup.arenaEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.BattleSessionSetup"
}

### Avatar.BattleSessionSetup.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.BattleSessionSetup"
}

### Avatar.BattleSessionSetup.battleCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.BattleSessionSetup"
}

### Avatar.BattleSessionSetup.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleSessionSetup"
}

### Avatar.BattleSessionSetup.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.BattleSessionSetup"
}

### Avatar.BattleSessionSetup.isReplayRecording

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.BattleSessionSetup"
}

### Avatar.BattleSessionSetup.registerArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleSessionSetup"
}

### Avatar.BattleSessionSetup.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.BattleSessionSetup"
}

### Avatar.CANT_SHOOT_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CHARGE_SHOT_BLOCKING", 
    "EMPTY_AUTO_CLIP", 
    "EMPTY_CLIP", 
    "GUN_OVERHEATED", 
    "LOW_CHARGE_SHOT_BLOCKING", 
    "NO_AMMO", 
    "RELOADING", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.CallbackDataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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

### Avatar.ClientChat

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "_ClientChat__actionHandlers", 
    "_ClientChat__baseChannelChatCommand", 
    "_ClientChat__baseChatCommand", 
    "_ClientChat__baseInviteCommand", 
    "_ClientChat__dataProcessors", 
    "_ClientChat__dataTimeProcessor", 
    "_ClientChat__getChatActionCallbacks", 
    "_ClientChat__inviteDataTimeProcessor", 
    "_ClientChat__onReceiveInvite", 
    "_ClientChat__receiveStreamedData", 
    "_ClientChat__systemMessageTimeProcessor", 
    "_processChatError", 
    "acceptPrebattleInvite", 
    "acquireRequestID", 
    "addFriend", 
    "addIgnored", 
    "broadcast", 
    "createBarterInvite", 
    "createChatChannel", 
    "createPrebattleInvite", 
    "createPrivate", 
    "destroyChatChannel", 
    "enterChat", 
    "findChatChannels", 
    "findUsers", 
    "getActiveInvites", 
    "getArchiveInvites", 
    "getChannelInfoById", 
    "leaveChat", 
    "logVivoxLogin", 
    "onChatAction", 
    "onChatActionFailure", 
    "rejectInvite", 
    "removeFriend", 
    "removeIgnored", 
    "requestChatChannelMembers", 
    "requestChatChannelMembersCount", 
    "requestFriendStatus", 
    "requestLastSysMessages", 
    "requestSystemChatChannels", 
    "requestUsersRoster", 
    "requestVOIPCredentials", 
    "sendChannelChatCommand", 
    "setChatActionsCallbacks", 
    "subscribeChatAction", 
    "unsubscribeChatAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.ClientChat._ClientChat__baseChannelChatCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat._ClientChat__baseChatCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat._ClientChat__baseInviteCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat._ClientChat__dataTimeProcessor

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat._ClientChat__getChatActionCallbacks

- Kind: method
- Signature: (self, action, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat._ClientChat__inviteDataTimeProcessor

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat._ClientChat__onReceiveInvite

- Kind: method
- Signature: (self, chatActionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat._ClientChat__receiveStreamedData

- Kind: method
- Signature: (self, streamID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat._ClientChat__systemMessageTimeProcessor

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat._processChatError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.acceptPrebattleInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.acquireRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.addFriend

- Kind: method
- Signature: (self, friendID, friendName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.addIgnored

- Kind: method
- Signature: (self, ignoredID, ignoredName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.broadcast

- Kind: method
- Signature: (self, channelId, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.createBarterInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.createChatChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.createPrebattleInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.createPrivate

- Kind: method
- Signature: (self, friendID, friendName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.destroyChatChannel

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.enterChat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.findChatChannels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.findUsers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.getActiveInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.getArchiveInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.getChannelInfoById

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.leaveChat

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.logVivoxLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.onChatAction

- Kind: method
- Signature: (self, chatActionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.onChatActionFailure

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.rejectInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.removeFriend

- Kind: method
- Signature: (self, friendID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.removeIgnored

- Kind: method
- Signature: (self, ignoredID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.requestChatChannelMembers

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.requestChatChannelMembersCount

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.requestFriendStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.requestLastSysMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.requestSystemChatChannels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.requestUsersRoster

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.requestVOIPCredentials

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.sendChannelChatCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.setChatActionsCallbacks

- Kind: method
- Signature: (self, callbacks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.subscribeChatAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientChat.unsubscribeChatAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientChat"
}

### Avatar.ClientVisibilityFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CLIENT_MASK", 
    "OBSERVER_OBJECTS", 
    "SERVER_MASK", 
    "updateSpaceVisibility"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.ClientVisibilityFlags.updateSpaceVisibility

- Kind: method
- Signature: (spaceID, clientVisibilityFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ClientVisibilityFlags"
}

### Avatar.CombatEquipmentManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_CombatEquipmentManager__calcBombsDistribution", 
    "_CombatEquipmentManager__delayedAreaDestroy", 
    "_CombatEquipmentManager__showMarkerCallback", 
    "_CombatEquipmentManager__triggerOnCombatEquipmentShot", 
    "createEquipmentSelectedArea", 
    "guiSessionProvider", 
    "handleKey", 
    "lastSmokeInfo", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCombatEquipmentShotLaunched", 
    "onSmoke", 
    "setEquipmentApplicationPoint", 
    "setGUIVisible", 
    "setVFXVisible", 
    "showCarpetBombing", 
    "showHittingArea", 
    "testArtyStrike", 
    "updatePlaneTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.CombatEquipmentManager._CombatEquipmentManager__calcBombsDistribution

- Kind: method
- Signature: (bombsCnt, areaWidth, areaLength)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager._CombatEquipmentManager__delayedAreaDestroy

- Kind: method
- Signature: (self, areaUID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager._CombatEquipmentManager__showMarkerCallback

- Kind: method
- Signature: (self, eq, pos, direction, time, areaUID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager._CombatEquipmentManager__triggerOnCombatEquipmentShot

- Kind: method
- Signature: (self, eventName, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager.createEquipmentSelectedArea

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager.lastSmokeInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager.onCombatEquipmentShotLaunched

- Kind: method
- Signature: (self, equipmentID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager.onSmoke

- Kind: method
- Signature: (self, smokeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager.setEquipmentApplicationPoint

- Kind: method
- Signature: (self, equipmentID, point, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager.setVFXVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager.showCarpetBombing

- Kind: method
- Signature: (self, equipmentID, pos, direction, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager.showHittingArea

- Kind: method
- Signature: (self, equipmentID, pos, direction, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager.testArtyStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.CombatEquipmentManager.updatePlaneTrajectory

- Kind: method
- Signature: (self, planeTrajectory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.CombatEquipmentManager"
}

### Avatar.DEFAULT_MARKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### Avatar.DEVELOPMENT_INFO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ATTACK_RESULT", 
    "BONUSES", 
    "ENABLE_SENDING_VEH_ATTRS_TO_CLIENT", 
    "EXPLOSION_RAY", 
    "FIRE_RESULT", 
    "FRONTLINE", 
    "QUERY_RESULT", 
    "SERVER_DEBUG", 
    "VEHICLE_ATTRS", 
    "VISIBILITY"
  ], 
  "bases": []
}

### Avatar.DIRECT_DETECTION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FORCED", 
    "ILLUMINATION_FLARE", 
    "RAYTRACE", 
    "RECON", 
    "SIGHT_POINTER_DETECTION", 
    "SIGHT_POINTER_IN_SECTOR", 
    "SPECIAL_RECON", 
    "SPECIAL_SIXTH_SENSE_TYPES", 
    "STEALTH_RADAR", 
    "UNSPOTTED"
  ], 
  "bases": []
}

### Avatar.DROWN_WARNING_LEVEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CAUTION", 
    "DANGER", 
    "SAFE", 
    "isDrowning"
  ], 
  "bases": []
}

### Avatar.DROWN_WARNING_LEVEL.isDrowning

- Kind: method
- Signature: (cls, warningLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DROWN_WARNING_LEVEL"
}

### Avatar.DUALGUN_CHARGER_ACTION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CANCEL", 
    "START_IMMEDIATELY", 
    "START_WITH_DELAY"
  ], 
  "bases": []
}

### Avatar.DUALGUN_CHARGER_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "APPLIED", 
    "BEFORE_PREPARING", 
    "CANCELED", 
    "PREPARING", 
    "UNAVAILABLE"
  ], 
  "bases": []
}

### Avatar.DUAL_GUN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE_GUN", 
    "COOLDOWNS", 
    "GUN_STATE", 
    "RELOAD_ORDER"
  ], 
  "bases": []
}

### Avatar.DeathFreeCamMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_DeathFreeCamMode__changeVehicle", 
    "_DeathFreeCamMode__getAliveAllies", 
    "_DeathFreeCamMode__onMarkersManagerMarkersCreated", 
    "_DeathFreeCamMode__onRespawnInfoUpdated", 
    "_DeathFreeCamMode__onVehicleFeedbackReceived", 
    "_createCamera", 
    "_raycastToTarget", 
    "alwaysReceiveKeyEvents", 
    "canObserveVehicle", 
    "destroy", 
    "disable", 
    "enable", 
    "getVehicleFollowTarget", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "isAttachedOnVehicle", 
    "isSelfVehicle", 
    "markersManager", 
    "onSwitchViewpoint", 
    "overridePose", 
    "selectPlayer", 
    "setForcedGuiControlMode", 
    "showFreeCamHints"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.VideoCameraControlMode", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### Avatar.DeathFreeCamMode._DeathFreeCamMode__changeVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode._DeathFreeCamMode__getAliveAllies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode._DeathFreeCamMode__onMarkersManagerMarkersCreated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode._DeathFreeCamMode__onRespawnInfoUpdated

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode._DeathFreeCamMode__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode._createCamera

- Kind: method
- Signature: (self, cameraDataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode._raycastToTarget

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode.canObserveVehicle

- Kind: method
- Signature: (player, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode.getVehicleFollowTarget

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode.isAttachedOnVehicle

- Kind: method
- Signature: (vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, cameraPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode.overridePose

- Kind: method
- Signature: (self, pos, rot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode.selectPlayer

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathFreeCamMode.showFreeCamHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathFreeCamMode"
}

### Avatar.DeathZoneTimerViewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "entered", 
    "finishTime", 
    "isCausingDamage", 
    "level", 
    "makeCloseAllState", 
    "makeCloseTimerState", 
    "needToCloseAll", 
    "needToCloseTimer", 
    "needToShow", 
    "totalTime", 
    "zoneID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.DeathZoneTimerViewState.makeCloseAllState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathZoneTimerViewState"
}

### Avatar.DeathZoneTimerViewState.makeCloseTimerState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathZoneTimerViewState"
}

### Avatar.DeathZoneTimerViewState.needToCloseAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathZoneTimerViewState"
}

### Avatar.DeathZoneTimerViewState.needToCloseTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathZoneTimerViewState"
}

### Avatar.DeathZoneTimerViewState.needToShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DeathZoneTimerViewState"
}

### Avatar.DebugLine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_setThickness", 
    "set", 
    "thickness"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.DebugLine._setThickness

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DebugLine"
}

### Avatar.DebugLine.set

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DebugLine"
}

### Avatar.DebugLine.thickness

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Avatar.DebugLine"
}

### Avatar.DestroyTimerViewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "code", 
    "level", 
    "makeCloseAllState", 
    "makeCloseTimerState", 
    "needToCloseAll", 
    "needToCloseTimer", 
    "needToShow", 
    "startTime", 
    "totalTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.DestroyTimerViewState.makeCloseAllState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DestroyTimerViewState"
}

### Avatar.DestroyTimerViewState.makeCloseTimerState

- Kind: method
- Signature: (cls, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DestroyTimerViewState"
}

### Avatar.DestroyTimerViewState.needToCloseAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DestroyTimerViewState"
}

### Avatar.DestroyTimerViewState.needToCloseTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DestroyTimerViewState"
}

### Avatar.DestroyTimerViewState.needToShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.DestroyTimerViewState"
}

### Avatar.ENTITY_IN_FOCUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DESTRUCTIBLE_ENTITY", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.EPIC_SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
  "attribute_names": [
    "BF_EB_AIRSTRIKE_ATK", 
    "BF_EB_AIRSTRIKE_DEF", 
    "BF_EB_AIR_STRIKE_WARNING", 
    "BF_EB_AIR_SUPPORT", 
    "BF_EB_ALL_ENEMIES_DESTROYED", 
    "BF_EB_BASE_CAPTURE_SIREN_SOUND", 
    "BF_EB_CLOSED_ZONE_ARTILLERY", 
    "BF_EB_ENTER_CLOSED_ZONE", 
    "BF_EB_ENTER_PROTECTION_ZONE", 
    "BF_EB_EQUIPMENT_SOUND_LIST", 
    "BF_EB_GENERAL", 
    "BF_EB_GLOBAL_MESSAGE", 
    "BF_EB_HQ_DESTROYED_ATK_OR_DEF", 
    "BF_EB_LANDING_ZONE_PROTECTION", 
    "BF_EB_MAIN_OBJECTIVES_ALL_DOWN", 
    "BF_EB_MAIN_OBJECTIVES_ONE_DESTROYED", 
    "BF_EB_MAIN_OBJECTIVES_ONLY_ONE_LEFT", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_ATK", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_DEF", 
    "BF_EB_NEW_OBJECTIVE", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_ATK", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_DEF", 
    "BF_EB_RANK_UP", 
    "BF_EB_RECOVERY_CANCELED", 
    "BF_EB_RECOVERY_REQUESTED", 
    "BF_EB_RECOVERY_SUCCESSFUL", 
    "BF_EB_REINFORCEMENTS_ARRIVED", 
    "BF_EB_REINFORCEMENTS_CEASED", 
    "BF_EB_RETREAT_SUCCESSFUL", 
    "BF_EB_SPECIFIC_TIME", 
    "BF_EB_START_BATTLE", 
    "BF_EB_STOP_TICKING", 
    "BF_EB_TIME_OUT", 
    "BF_EB_VO_MESSAGES", 
    "BF_EB_WPN_ZONE_PROTECTION", 
    "BF_EB_ZONE_CAPTURED_ATK", 
    "BF_EB_ZONE_CAPTURED_DEF", 
    "BF_EB_ZONE_CONTESTED_ATK", 
    "BF_EB_ZONE_CONTESTED_DEF", 
    "EB_ABILITY_MINEFIELD_APPLY", 
    "EB_ABILITY_MINEFIELD_BLOCK", 
    "EB_ABILITY_MINEFIELD_HITS_TARGET", 
    "EB_ABILITY_RENOVATION_COMPLETED", 
    "EB_ABILITY_STEALTH_START", 
    "EB_ABILITY_STEALTH_STOP", 
    "EB_READY_FOR_DEPLOYMENT", 
    "EB_TANKS_UNLOCKED", 
    "EB_UI_ADD_TIME_EMERGENCE", 
    "EB_UI_CANNON_DESTRUCTION_CROSS", 
    "EB_UI_CANNON_DESTRUCTION_DISAPPEARANCE", 
    "EB_UI_CANNON_DESTRUCTION_EMERGENCE", 
    "EB_UI_REPPAIR_POINT_COMPLETED", 
    "EB_UI_REPPAIR_POINT_PROGRESS", 
    "EB_UI_REPPAIR_POINT_PROGRESS_STOP", 
    "EB_VO_RESERVE_UNLOCKED", 
    "EB_VO_RESERVE_UPGRADED", 
    "EB_VO_TANKS_UNLOCKED", 
    "EPIC_MSG_SOUNDS_ENABLED", 
    "EQUIPMENT_ACTIVATED", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "GUI_MAIN_AWARD", 
    "GUI_REWARD_SCREEN", 
    "HANGAR", 
    "PROGRESS_PAGE_ENTER", 
    "PROGRESS_PAGE_EXIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.FilterLagEmulator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_FilterLagEmulator__onCallback", 
    "click", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.FilterLagEmulator._FilterLagEmulator__onCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.FilterLagEmulator"
}

### Avatar.FilterLagEmulator.click

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.FilterLagEmulator"
}

### Avatar.FilterLagEmulator.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.FilterLagEmulator"
}

### Avatar.FilterLagEmulator.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.FilterLagEmulator"
}

### Avatar.GUI_CTRL_MODE_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### Avatar.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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

### Avatar.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IAppLoader"
}

### Avatar.IBattleDynamicObjectsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleDynamicObjectsCache"
}

### Avatar.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleDynamicObjectsCache"
}

### Avatar.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleDynamicObjectsCache"
}

### Avatar.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleDynamicObjectsCache"
}

### Avatar.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### Avatar.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IBattleSessionProvider"
}

### Avatar.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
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

### Avatar.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IConnectionManager"
}

### Avatar.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### Avatar.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ILobbyContext"
}

### Avatar.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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

### Avatar.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.ISettingsCore"
}

### Avatar.IStatisticsCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.IStatisticsCollector.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IStatisticsCollector"
}

### Avatar.IStatisticsCollector.getSessionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IStatisticsCollector"
}

### Avatar.IStatisticsCollector.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IStatisticsCollector"
}

### Avatar.IStatisticsCollector.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IStatisticsCollector"
}

### Avatar.IStatisticsCollector.needCollectSessionData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IStatisticsCollector"
}

### Avatar.IStatisticsCollector.needCollectSystemData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IStatisticsCollector"
}

### Avatar.IStatisticsCollector.noteHangarLoadingState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IStatisticsCollector"
}

### Avatar.IStatisticsCollector.noteLastArenaData

- Kind: method
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IStatisticsCollector"
}

### Avatar.IStatisticsCollector.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IStatisticsCollector"
}

### Avatar.IStatisticsCollector.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IStatisticsCollector"
}

### Avatar.IStatisticsCollector.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.IStatisticsCollector"
}

### Avatar.IStatisticsCollector.update

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.IStatisticsCollector"
}

### Avatar.ITEM_TYPE_INDICES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### Avatar.KillCamMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_KillCamMode__displayKillCamAnimationEffects", 
    "_KillCamMode__enableEdgeDrawing", 
    "_KillCamMode__fadeAndLeaveKillCam", 
    "_KillCamMode__fadeAndPrepareKillCamData", 
    "_KillCamMode__fadeScreen", 
    "_KillCamMode__forceExitKillCamScene", 
    "_KillCamMode__initializeSimulationData", 
    "_KillCamMode__isDistanceFarEnough", 
    "_KillCamMode__isRicochet", 
    "_KillCamMode__notifyKillCamCtrl", 
    "_KillCamMode__onAllVehiclesLoaded", 
    "_KillCamMode__onArenaPeriodChanged", 
    "_KillCamMode__onRespawnInfoUpdate", 
    "_KillCamMode__onSwitchToPostmortem", 
    "_KillCamMode__onVehicleAnimationFinished", 
    "_KillCamMode__onVehicleRespawn", 
    "_KillCamMode__pauseResumeChanged", 
    "_KillCamMode__prepareAnimationsAndCam", 
    "_KillCamMode__setBlackScreen", 
    "_KillCamMode__simulatedSceneEnded", 
    "_KillCamMode__skipKillCam", 
    "_KillCamMode__startBlackScreen", 
    "_KillCamMode__startKillCamSimulation", 
    "_KillCamMode__startScreenFade", 
    "_KillCamMode__stopParticlesAfterShot", 
    "_canSkipKillCamera", 
    "_checkSimulationAvailability", 
    "_handleModeExecution", 
    "_leaveMode", 
    "_switchToCtrlMode", 
    "_validateRawSimulationData", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "handleReplayKeyEvent", 
    "isSelfVehicle", 
    "togglePauseKillCam"
  ], 
  "bases": [
    "AvatarInputHandler.kill_cam_modes.KillModeBase"
  ]
}

### Avatar.KillCamMode._KillCamMode__displayKillCamAnimationEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__enableEdgeDrawing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__fadeAndLeaveKillCam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__fadeAndPrepareKillCamData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__fadeScreen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__forceExitKillCamScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__initializeSimulationData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__isDistanceFarEnough

- Kind: method
- Signature: (self, simulationData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__isRicochet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__notifyKillCamCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__onAllVehiclesLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__onArenaPeriodChanged

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__onRespawnInfoUpdate

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__onSwitchToPostmortem

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__onVehicleAnimationFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__onVehicleRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__pauseResumeChanged

- Kind: method
- Signature: (self, pause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__prepareAnimationsAndCam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__setBlackScreen

- Kind: method
- Signature: (self, isFadeToBlack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__simulatedSceneEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__skipKillCam

- Kind: method
- Signature: (self, simulationAvailability)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__startBlackScreen

- Kind: method
- Signature: (self, isFadeToBlack, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__startKillCamSimulation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__startScreenFade

- Kind: method
- Signature: (self, isFadeToBlack, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._KillCamMode__stopParticlesAfterShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._canSkipKillCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._checkSimulationAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._handleModeExecution

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._leaveMode

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._switchToCtrlMode

- Kind: method
- Signature: (self, targetMode, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode._validateRawSimulationData

- Kind: method
- Signature: (self, rawSimulationData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode.enable

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode.handleReplayKeyEvent

- Kind: method
- Signature: (self, isDown, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.KillCamMode.togglePauseKillCam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.KillCamMode"
}

### Avatar.LOG_CODEPOINT_WARNING

- Kind: function
- Signature: (*kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.LOG_NOTE

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.LookAtKillerMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_LookAtKillerMode__handleCameraRotation", 
    "_LookAtKillerMode__handleLookAtKillerFlow", 
    "_LookAtKillerMode__startCameraRotation", 
    "_handleModeExecution", 
    "_leaveMode"
  ], 
  "bases": [
    "AvatarInputHandler.kill_cam_modes.KillModeBase"
  ]
}

### Avatar.LookAtKillerMode._LookAtKillerMode__handleCameraRotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.LookAtKillerMode"
}

### Avatar.LookAtKillerMode._LookAtKillerMode__handleLookAtKillerFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.LookAtKillerMode"
}

### Avatar.LookAtKillerMode._LookAtKillerMode__startCameraRotation

- Kind: method
- Signature: (self, simAvailability)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.LookAtKillerMode"
}

### Avatar.LookAtKillerMode._handleModeExecution

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.LookAtKillerMode"
}

### Avatar.LookAtKillerMode._leaveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.LookAtKillerMode"
}

### Avatar.MOVEMENT_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BACKWARD", 
    "BLOCK_TRACKS", 
    "CRUISE_CONTROL25", 
    "CRUISE_CONTROL50", 
    "FORWARD", 
    "ROTATE_LEFT", 
    "ROTATE_RIGHT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.Milestones

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

### Avatar.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.PlayerAvatar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 293, 
  "attribute_names": [
    "_PlayerAvatar__applyTimeAndWeatherSettings", 
    "_PlayerAvatar__cancelWaitingForCharge", 
    "_PlayerAvatar__cantMoveCriticals", 
    "_PlayerAvatar__cantShootCriticals", 
    "_PlayerAvatar__clearTimedOutShooting", 
    "_PlayerAvatar__controlAnotherVehicleAfteraction", 
    "_PlayerAvatar__controlAnotherVehicleWait", 
    "_PlayerAvatar__couldToggleGUIVisibility", 
    "_PlayerAvatar__createFakeCameraMatrix", 
    "_PlayerAvatar__damageInfoCriticals", 
    "_PlayerAvatar__damageInfoDestructions", 
    "_PlayerAvatar__damageInfoHealings", 
    "_PlayerAvatar__damageInfoNoNotification", 
    "_PlayerAvatar__destroyGUI", 
    "_PlayerAvatar__doCmd", 
    "_PlayerAvatar__doSetForcedGuiControlMode", 
    "_PlayerAvatar__dumpVehicleState", 
    "_PlayerAvatar__dynamicObjectsCache", 
    "_PlayerAvatar__getAdditiveShotDispersionFactor", 
    "_PlayerAvatar__getBattleEventsAdditionalData", 
    "_PlayerAvatar__getDetailedVehicleDescriptor", 
    "_PlayerAvatar__getLeftTime", 
    "_PlayerAvatar__getRequestID", 
    "_PlayerAvatar__getSoundTypeForTracks", 
    "_PlayerAvatar__guiSetTargetInFocus", 
    "_PlayerAvatar__gunDamagedSound", 
    "_PlayerAvatar__initGUI", 
    "_PlayerAvatar__initGunRotator", 
    "_PlayerAvatar__isGuiCtrlModeMovingDisabled", 
    "_PlayerAvatar__isOwnBarrelUnderWater", 
    "_PlayerAvatar__isOwnVehicleSwitchingSiegeMode", 
    "_PlayerAvatar__makeScreenShot", 
    "_PlayerAvatar__onAction", 
    "_PlayerAvatar__onArenaPeriodChange", 
    "_PlayerAvatar__onArenaVehicleKilled", 
    "_PlayerAvatar__onInitStepCompleted", 
    "_PlayerAvatar__onSetOwnVehicleAuxPhysicsData", 
    "_PlayerAvatar__onSiegeStateUpdated", 
    "_PlayerAvatar__onStreamCompletePredef", 
    "_PlayerAvatar__onTimedOutCharge", 
    "_PlayerAvatar__onVehicleInfoAddedForStartVisual", 
    "_PlayerAvatar__onVehiclesListUpdatedForStartVisual", 
    "_PlayerAvatar__playOwnVehicleAutorotationSound", 
    "_PlayerAvatar__processVehicleAmmo", 
    "_PlayerAvatar__processVehicleEquipments", 
    "_PlayerAvatar__reloadGUI", 
    "_PlayerAvatar__reportClientStats", 
    "_PlayerAvatar__reportLag", 
    "_PlayerAvatar__setIsOnArena", 
    "_PlayerAvatar__showDamageIconAndPlaySound", 
    "_PlayerAvatar__showTimedOutShooting", 
    "_PlayerAvatar__startGUI", 
    "_PlayerAvatar__startVehicleVisual", 
    "_PlayerAvatar__startWaitingForCharge", 
    "_PlayerAvatar__startWaitingForShot", 
    "_PlayerAvatar__tryChargeCallback", 
    "_PlayerAvatar__tryShootCallback", 
    "_PlayerAvatar__updateConsumablesProcessors", 
    "_PlayerAvatar__updateCruiseControlPanel", 
    "_PlayerAvatar__updateVehicleSetting", 
    "_PlayerAvatar__updateVehicleStatus", 
    "_PlayerAvatar__verifyShooting", 
    "_PlayerAvatar__waitVehicleInfoForStartVisual", 
    "_chunk_destruction_lifecycle_v7", 
    "_doCmdInt", 
    "_doCmdInt2", 
    "_doCmdInt2Str", 
    "_doCmdInt3", 
    "_doCmdInt3Str", 
    "_doCmdInt4", 
    "_doCmdIntArr", 
    "_doCmdIntArrStrArr", 
    "_doCmdIntStr", 
    "_doCmdNoArgs", 
    "_doCmdStr", 
    "_doCmdStrArr", 
    "_mautorepair_original_on_enter_world", 
    "_mautorepair_original_on_leave_world", 
    "_mod_mring_xray50m_original_on_enter_world", 
    "_mod_mring_xray50m_original_on_leave_world", 
    "_mtvm_original_on_enter_world", 
    "_mtvm_original_on_leave_world", 
    "_update", 
    "_vegcam_original_enter", 
    "_vegcam_original_leave", 
    "activateGoodie", 
    "addBotToArena", 
    "addBotToArenaEx", 
    "addOrRemoveMarkerTo", 
    "aimingInfo", 
    "appLoader", 
    "autoAim", 
    "autoAimVehicle", 
    "banUnbanUser", 
    "battleEventsSummary", 
    "beforeSetupUpdate", 
    "bwProto", 
    "canMakeDualShot", 
    "cancelChargeCB", 
    "cancelShootingCB", 
    "cancelWaitingForShot", 
    "change_rank_xp", 
    "connectionMgr", 
    "consistentMatrices", 
    "controlAnotherVehicle", 
    "deviceStates", 
    "dropStopUntilFireMode", 
    "enableOwnVehicleAutorotation", 
    "enableServerAim", 
    "enemySPGHit", 
    "enemySPGShotSound", 
    "explodeProjectile", 
    "fireInVehicle", 
    "flGetAbilitiesProperties", 
    "followTeamID", 
    "getAttachedVehicleTurretMatrix", 
    "getForcedGuiControlModeFlags", 
    "getOwnVehicleHullAimingPitch", 
    "getOwnVehicleMatrix", 
    "getOwnVehiclePosition", 
    "getOwnVehicleShotDispersionAngle", 
    "getOwnVehicleSpeeds", 
    "getOwnVehicleStabilisedMatrix", 
    "getVehicleAttached", 
    "getVehicleDescriptor", 
    "guiSessionProvider", 
    "handleKey", 
    "handleKeyEvent", 
    "handleVehicleCollidedVehicle", 
    "hasBonusCap", 
    "hotReloadCGF", 
    "inCharge", 
    "initCompleted", 
    "initSpace", 
    "isDisableRespawnMode", 
    "isForcedGuiControlMode", 
    "isObserver", 
    "isOnArena", 
    "isOwnBarrelUnderWater", 
    "isPlayerInSquad", 
    "isSimulationSceneActive", 
    "isSynchronized", 
    "isVehicleAlive", 
    "isVehicleDrowning", 
    "isVehicleMoving", 
    "isVehicleOverturned", 
    "isVehiclesColorized", 
    "isWaitingForShot", 
    "killEngine", 
    "leaveArena", 
    "loadPrerequisites", 
    "lobbyContext", 
    "logBattleLoadingFinished", 
    "logXMPPEvents", 
    "magneticAutoAimTags", 
    "makeDefaultAvatarShotParams", 
    "makeDenunciation", 
    "makeVehicleMovementCommandByKeys", 
    "messenger_onActionByServer_chat2", 
    "modifyPlayerRelations", 
    "moveVehicle", 
    "moveVehicleByCurrentKeys", 
    "muteSounds", 
    "onAutoAimVehicleLost", 
    "onBattleEvents", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCmdResponse", 
    "onCmdResponseExt", 
    "onCollisionWithVehicle", 
    "onDynamicComponentCreated", 
    "onEnterWorld", 
    "onFrictionWithVehicle", 
    "onIGRTypeChanged", 
    "onKickedFromArena", 
    "onKickedFromServer", 
    "onLeaveWorld", 
    "onLockTarget", 
    "onLoginToCellFailed", 
    "onObservedByEnemy", 
    "onPrereqsLoaded", 
    "onRandomEvent", 
    "onRankUpdated", 
    "onRepairPointAction", 
    "onRoundFinished", 
    "onSightPointerEnemySpotted", 
    "onSightPointerInSectorChanged", 
    "onSightPointerVehicleDetected", 
    "onSpaceLoaded", 
    "onStreamComplete", 
    "onSwitchViewpoint", 
    "onTokenReceived", 
    "onUnitCallOk", 
    "onUnitError", 
    "onVehicleChanged", 
    "physicModeChanged", 
    "playSoundIfNotMuted", 
    "predictVehicleSetting", 
    "prerequisites", 
    "processInvitations", 
    "projectileMover", 
    "receiveAccountStats", 
    "receiveBattleResults", 
    "receiveEmptyBattleResults", 
    "receiveNotification", 
    "receivePhysicsDebugInfo", 
    "redrawVehicleOnRespawn", 
    "reload", 
    "reloadPlans", 
    "replenishAmmo", 
    "requestAccountStats", 
    "requestToken", 
    "resetVehicleAmmo", 
    "selectPlayer", 
    "setClientReady", 
    "setComponentsVisibility", 
    "setForcedGuiControlMode", 
    "setIsObserver", 
    "setPlayerReadyToBattle", 
    "setProjectilesPause", 
    "setUpdatedGoodiesSnapshot", 
    "setVehicleOverturned", 
    "set_isGunLocked", 
    "set_observableTeamID", 
    "set_ownVehicleAuxPhysicsData", 
    "set_ownVehicleGear", 
    "set_ownVehicleHullAimingPitchPacked", 
    "set_playerVehicleID", 
    "settingsCore", 
    "shoot", 
    "shootDualGun", 
    "showDevelopmentInfo", 
    "showOtherVehicleDamagedDevices", 
    "showOwnVehicleHitDirection", 
    "showShotResults", 
    "showTracer", 
    "showVehicleDamageInfo", 
    "showVehicleError", 
    "startResurrecting", 
    "startWaitingForShot", 
    "statsCollector", 
    "stopSetupSelection", 
    "stopTracer", 
    "storeClientCtx", 
    "syncVehicleAttrs", 
    "target", 
    "targetBlur", 
    "targetFocus", 
    "teleportVehicle", 
    "tuneupVehicle", 
    "tuneupVehiclePhysics", 
    "update", 
    "updateArena", 
    "updateAvatarPrivateStats", 
    "updateBurnoutUnavailable", 
    "updateBurnoutWarning", 
    "updateCarriedFlagPositions", 
    "updateDeathZoneWarningNotification

### Avatar.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__clearTimedOutShooting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction

- Kind: method
- Signature: (self, vehicleID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait

- Kind: method
- Signature: (self, vehicleID, callback, waitCallsLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__destroyGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__doCmd

- Kind: method
- Signature: (self, doCmdMethod, cmd, callback, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode

- Kind: method
- Signature: (self, value, enableAiming)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__dumpVehicleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__getLeftTime

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__getRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks

- Kind: method
- Signature: (self, deviceName, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus

- Kind: method
- Signature: (self, entity, isFocused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__gunDamagedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__initGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__initGunRotator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__makeScreenShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__onAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__onArenaPeriodChange

- Kind: method
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__onInitStepCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated

- Kind: method
- Signature: (self, vehicleID, newState, timeToNextState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__onTimedOutCharge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__processVehicleAmmo

- Kind: method
- Signature: (self, vehicleID, compactDescr, quantity, quantityInClip, _, __, ___)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__processVehicleEquipments

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__reloadGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__reportClientStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__reportLag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__setIsOnArena

- Kind: method
- Signature: (self, onArena)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__showTimedOutShooting

- Kind: method
- Signature: (self, shotParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__startGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__startWaitingForCharge

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__startWaitingForShot

- Kind: method
- Signature: (self, shotParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__tryChargeCallback

- Kind: method
- Signature: (self, chargeActionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__tryShootCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__updateVehicleSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__updateVehicleStatus

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__verifyShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual

- Kind: method
- Signature: (self, vehicle, resetControllers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._doCmdInt

- Kind: method
- Signature: (self, cmd, int1, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._doCmdInt2

- Kind: method
- Signature: (self, cmd, int1, int2, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._doCmdInt2Str

- Kind: method
- Signature: (self, cmd, int1, int2, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._doCmdInt3

- Kind: method
- Signature: (self, cmd, int1, int2, int3, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._doCmdInt3Str

- Kind: method
- Signature: (self, cmd, int1, int2, int3, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._doCmdInt4

- Kind: method
- Signature: (self, cmd, int1, int2, int3, int4, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._doCmdIntArr

- Kind: method
- Signature: (self, cmd, arr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._doCmdIntArrStrArr

- Kind: method
- Signature: (self, cmd, intArr, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._doCmdIntStr

- Kind: method
- Signature: (self, cmd, int1, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._doCmdNoArgs

- Kind: method
- Signature: (self, cmd, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._doCmdStr

- Kind: method
- Signature: (self, cmd, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._doCmdStrArr

- Kind: method
- Signature: (self, cmd, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._mautorepair_original_on_enter_world

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._mautorepair_original_on_leave_world

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._mod_mring_xray50m_original_on_enter_world

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._mod_mring_xray50m_original_on_leave_world

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._mtvm_original_on_enter_world

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._mtvm_original_on_leave_world

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._vegcam_original_enter

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar._vegcam_original_leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.activateGoodie

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.addBotToArena

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.addBotToArenaEx

- Kind: method
- Signature: (self, vehicleTypeName, team, *moduleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.addOrRemoveMarkerTo

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.aimingInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.autoAim

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.autoAimVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.banUnbanUser

- Kind: method
- Signature: (self, accountDBID, restrType, banPeriod, reason, isBan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.battleEventsSummary

- Kind: method
- Signature: (self, summary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.beforeSetupUpdate

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.canMakeDualShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.cancelChargeCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.cancelShootingCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.cancelWaitingForShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.change_rank_xp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.consistentMatrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.controlAnotherVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.deviceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.dropStopUntilFireMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.enableOwnVehicleAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.enableServerAim

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.enemySPGHit

- Kind: method
- Signature: (self, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.enemySPGShotSound

- Kind: method
- Signature: (self, shooterPosition, targetPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.explodeProjectile

- Kind: method
- Signature: (self, shotID, effectsIndex, prefabEffIndex, effectMaterialIndex, shellTypeIdx, shellCaliber, endPoint, velocityDir, speed, damagedDestructibles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.fireInVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.flGetAbilitiesProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.followTeamID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.getAttachedVehicleTurretMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.getForcedGuiControlModeFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.getOwnVehicleHullAimingPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.getOwnVehicleMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.getOwnVehiclePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.getOwnVehicleShotDispersionAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.getOwnVehicleSpeeds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.getOwnVehicleStabilisedMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.getVehicleAttached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.getVehicleDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.handleVehicleCollidedVehicle

- Kind: method
- Signature: (self, vehA, vehB, hitPt, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.hasBonusCap

- Kind: method
- Signature: (self, bonusCap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.hotReloadCGF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.inCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.initCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.initSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.isDisableRespawnMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.isForcedGuiControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.isObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.isOnArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.isOwnBarrelUnderWater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.isPlayerInSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.isSimulationSceneActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.isSynchronized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.isVehicleAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.isVehicleDrowning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.isVehicleMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.isVehicleOverturned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.isVehiclesColorized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.isWaitingForShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.killEngine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.leaveArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.loadPrerequisites

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.logBattleLoadingFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.logXMPPEvents

- Kind: method
- Signature: (self, intArr, strArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.magneticAutoAimTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.makeDefaultAvatarShotParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.makeDenunciation

- Kind: method
- Signature: (self, violatorID, topicID, violatorKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.makeVehicleMovementCommandByKeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.messenger_onActionByServer_chat2

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.modifyPlayerRelations

- Kind: method
- Signature: (self, targetVehicleID, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.moveVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.moveVehicleByCurrentKeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.muteSounds

- Kind: method
- Signature: (self, newMuteSounds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onAutoAimVehicleLost

- Kind: method
- Signature: (self, lossReasonFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onBattleEvents

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onCmdResponse

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onCmdResponseExt

- Kind: method
- Signature: (self, requestID, resultID, errorStr, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onCollisionWithVehicle

- Kind: method
- Signature: (self, point, energy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onFrictionWithVehicle

- Kind: method
- Signature: (self, otherID, frictionPoint, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onIGRTypeChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onKickedFromArena

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onLockTarget

- Kind: method
- Signature: (self, state, playVoiceNotifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onLoginToCellFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onObservedByEnemy

- Kind: method
- Signature: (self, vehicleID, detectionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onPrereqsLoaded

- Kind: method
- Signature: (self, resNames, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onRandomEvent

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onRankUpdated

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onRepairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onRoundFinished

- Kind: method
- Signature: (self, winnerTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onSightPointerEnemySpotted

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onSightPointerInSectorChanged

- Kind: method
- Signature: (self, isScanning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onSightPointerVehicleDetected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onSpaceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onStreamComplete

- Kind: method
- Signature: (self, streamID, desc, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onUnitCallOk

- Kind: method
- Signature: (self, requestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onUnitError

- Kind: method
- Signature: (self, requestID, curUnitMgrID, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.physicModeChanged

- Kind: method
- Signature: (self, newMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.playSoundIfNotMuted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.predictVehicleSetting

- Kind: method
- Signature: (self, vehicleID, code, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.processInvitations

- Kind: method
- Signature: (self, invitations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.projectileMover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.receiveAccountStats

- Kind: method
- Signature: (self, requestID, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.receiveBattleResults

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.receiveEmptyBattleResults

- Kind: method
- Signature: (self, _isSuccess, _data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.receiveNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.receivePhysicsDebugInfo

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.redrawVehicleOnRespawn

- Kind: method
- Signature: (self, vehicleID, newVehCompactDescr, newVehOutfitCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.reloadPlans

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.replenishAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.requestAccountStats

- Kind: method
- Signature: (self, names, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.requestToken

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.resetVehicleAmmo

- Kind: method
- Signature: (self, oldCompactDescr, newCompactDescr, quantity, stage, timeRemaining, totalTime, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.selectPlayer

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.setClientReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.setComponentsVisibility

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.setForcedGuiControlMode

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.setIsObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.setPlayerReadyToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.setProjectilesPause

- Kind: method
- Signature: (self, isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.setUpdatedGoodiesSnapshot

- Kind: method
- Signature: (self, updatedSnapshot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.setVehicleOverturned

- Kind: method
- Signature: (self, isOverturned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.set_isGunLocked

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.set_observableTeamID

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.set_ownVehicleAuxPhysicsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.set_ownVehicleGear

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.set_ownVehicleHullAimingPitchPacked

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.set_playerVehicleID

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.shoot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.shootDualGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.showDevelopmentInfo

- Kind: method
- Signature: (self, code, arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.showOtherVehicleDamagedDevices

- Kind: method
- Signature: (self, vehicleID, damagedExtras, destroyedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.showOwnVehicleHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, crits, isBlocked, isShellHE, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.showShotResults

- Kind: method
- Signature: (self, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.showTracer

- Kind: method
- Signature: (self, shooterID, shotID, isRicochet, effectsIndex, prefabEffIndex, shellTypeIdx, shellCaliber, refStartPoint, velocity, gravity, maxShotDist, gunIndex, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.showVehicleDamageInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.showVehicleError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.startResurrecting

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.startWaitingForShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.stopSetupSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.stopTracer

- Kind: method
- Signature: (self, shotID, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.storeClientCtx

- Kind: method
- Signature: (self, clientCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.syncVehicleAttrs

- Kind: method
- Signature: (self, vehicleID, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.targetBlur

- Kind: method
- Signature: (self, prevEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.targetFocus

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.teleportVehicle

- Kind: method
- Signature: (self, position, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.tuneupVehicle

- Kind: method
- Signature: (self, jsonStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.tuneupVehiclePhysics

- Kind: method
- Signature: (self, jsonStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.update

- Kind: method
- Signature: (self, pickledDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateArena

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateBurnoutUnavailable

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateBurnoutWarning

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateCarriedFlagPositions

- Kind: method
- Signature: (self, flagIDs, positions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateDeathZoneWarningNotification

- Kind: method
- Signature: (self, enable, playerEntering, strikeTime, waveDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateDestroyedDevicesIsRepairing

- Kind: method
- Signature: (self, vehicleID, extraIndex, progress, timeLeft, repairMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateDrownLevel

- Kind: method
- Signature: (self, vehicleID, level, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateDualGunState

- Kind: method
- Signature: (self, vehicleID, activeGun, gunStates, cooldownTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateDualGunStatus

- Kind: method
- Signature: (self, vehicleID, status, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateGunMarker

- Kind: method
- Signature: (self, vehicleID, shotPos, shotVec, dispersionAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateMultiGunCollisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateOverturnLevel

- Kind: method
- Signature: (self, vehicleID, level, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updatePersonalDeathZoneWarningNotification

- Kind: method
- Signature: (self, visible, strikeDelay, launchTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateQuestProgress

- Kind: method
- Signature: (self, questID, progressesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateResourceAmount

- Kind: method
- Signature: (self, resourcePointID, newAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateSiegeStateStatus

- Kind: method
- Signature: (self, vehicleID, status, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateTargetVehicleID

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateTargetingInfo

- Kind: method
- Signature: (self, entityId, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed, shotDispMultiplierFactor, gunShotDispersionFactorsTurretRotation, chassisShotDispersionFactorsMovement, chassisShotDispersionFactorsRotation, gunShotDispersionFactorsAfterShot, aimingTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateVehicleAmmo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateVehicleAmmoStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateVehicleClipReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateVehicleDeathZoneTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateVehicleDestroyTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateVehicleGunReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, health, deathReasonID, isCrewActive, isRespawn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateVehicleOptionalDeviceStatus

- Kind: method
- Signature: (self, vehicleID, deviceID, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, vehicleID, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateVehicleSetting

- Kind: method
- Signature: (self, vehicleID, code, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.updateVehicleSettings

- Kind: method
- Signature: (self, vehicleSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.userSeesWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.vehicle_onAppearanceReady

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.vehicle_onLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.verifyShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PlayerAvatar.waitForPlayerChoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PlayerAvatar"
}

### Avatar.PostMortemControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "OBSERVE_VEH_DATA", 
    "_IS_POSTMORTEM_DELAY_ENABLED", 
    "_PostMortemControlMode__CAM_FLUENCY", 
    "_PostMortemControlMode__aimOffset", 
    "_PostMortemControlMode__canSwitchVehicle", 
    "_PostMortemControlMode__connectToArena", 
    "_PostMortemControlMode__disconnectFromArena", 
    "_PostMortemControlMode__doPreBind", 
    "_PostMortemControlMode__fakeSwitchToVehicle", 
    "_PostMortemControlMode__finishCameraTransition", 
    "_PostMortemControlMode__getCameraTransitionDuration", 
    "_PostMortemControlMode__getInitialVehicleID", 
    "_PostMortemControlMode__getValidVehicleID", 
    "_PostMortemControlMode__getVehicleMatrix", 
    "_PostMortemControlMode__handleVehicleChange", 
    "_PostMortemControlMode__hasCameraTransitionDuration", 
    "_PostMortemControlMode__isVehicleSwitchFailed", 
    "_PostMortemControlMode__onArenaVehicleKilled", 
    "_PostMortemControlMode__onPeriodChange", 
    "_PostMortemControlMode__onRespawnInfoUpdated", 
    "_PostMortemControlMode__onVehicleFeedbackReceived", 
    "_PostMortemControlMode__onVehicleLeaveWorld", 
    "_PostMortemControlMode__processRespawn", 
    "_PostMortemControlMode__resetSwitchType", 
    "_PostMortemControlMode__setCurrentVehicleID", 
    "_PostMortemControlMode__startPostmortemDelay", 
    "_PostMortemControlMode__switch", 
    "_PostMortemControlMode__switchToVehicle", 
    "_PostMortemControlMode__switchToViewpoint", 
    "_PostMortemControlMode__transitionToCurrentVehicle", 
    "_destroyPostmortemDelay", 
    "_isPostmortemDelayEnabled", 
    "_onMatrixBound", 
    "_onPostmortemDelayStart", 
    "_onPostmortemDelayStop", 
    "_switchToCtrlMode", 
    "aimingMode", 
    "altTargetMode", 
    "camera", 
    "create", 
    "curPostmortemDelay", 
    "curVehicleID", 
    "destroy", 
    "disable", 
    "enable", 
    "getIsPostmortemDelayEnabled", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isEnabled", 
    "isSelfVehicle", 
    "onRecreateDevice", 
    "onSwitchViewpoint", 
    "prerequisites", 
    "selectPlayer", 
    "selectViewPoint", 
    "setGUIVisible", 
    "setIsPostmortemDelayEnabled"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### Avatar.PostMortemControlMode._PostMortemControlMode__canSwitchVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__connectToArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__disconnectFromArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__doPreBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__fakeSwitchToVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__finishCameraTransition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__getCameraTransitionDuration

- Kind: method
- Signature: (self, sourceVehicleID, targetVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__getInitialVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__getValidVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__getVehicleMatrix

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__handleVehicleChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__hasCameraTransitionDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__isVehicleSwitchFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__onArenaVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__onPeriodChange

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__onRespawnInfoUpdated

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__onVehicleLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__processRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__resetSwitchType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__setCurrentVehicleID

- Kind: method
- Signature: (self, newVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__startPostmortemDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__switch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__switchToVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__switchToViewpoint

- Kind: method
- Signature: (self, toId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._PostMortemControlMode__transitionToCurrentVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._destroyPostmortemDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._isPostmortemDelayEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._onMatrixBound

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._onPostmortemDelayStart

- Kind: method
- Signature: (self, killerVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._onPostmortemDelayStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode._switchToCtrlMode

- Kind: method
- Signature: (self, targetMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.aimingMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.altTargetMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.curPostmortemDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.curVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.getIsPostmortemDelayEnabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, cameraPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.selectPlayer

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.selectViewPoint

- Kind: method
- Signature: (self, pointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.PostMortemControlMode.setIsPostmortemDelayEnabled

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.PostMortemControlMode"
}

### Avatar.RangeStreamIDCallbacks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_RangeStreamIDCallbacks__getKeySequence", 
    "addRangeCallback", 
    "clear", 
    "delRangeCallback", 
    "getCallbackForStreamID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.RangeStreamIDCallbacks._RangeStreamIDCallbacks__getKeySequence

- Kind: method
- Signature: (self, range)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.RangeStreamIDCallbacks"
}

### Avatar.RangeStreamIDCallbacks.addRangeCallback

- Kind: method
- Signature: (self, range, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.RangeStreamIDCallbacks"
}

### Avatar.RangeStreamIDCallbacks.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.RangeStreamIDCallbacks"
}

### Avatar.RangeStreamIDCallbacks.delRangeCallback

- Kind: method
- Signature: (self, range)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.RangeStreamIDCallbacks"
}

### Avatar.RangeStreamIDCallbacks.getCallbackForStreamID

- Kind: method
- Signature: (self, streamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.RangeStreamIDCallbacks"
}

### Avatar.RespawnDeathMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_RespawnDeathMode__aimOffset", 
    "aimingMode", 
    "camera", 
    "create", 
    "curVehicleID", 
    "destroy", 
    "disable", 
    "enable", 
    "guiSessionProvider", 
    "handleMouseEvent", 
    "isEnabled"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

### Avatar.RespawnDeathMode.aimingMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.RespawnDeathMode"
}

### Avatar.RespawnDeathMode.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.RespawnDeathMode"
}

### Avatar.RespawnDeathMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.RespawnDeathMode"
}

### Avatar.RespawnDeathMode.curVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.RespawnDeathMode"
}

### Avatar.RespawnDeathMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.RespawnDeathMode"
}

### Avatar.RespawnDeathMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.RespawnDeathMode"
}

### Avatar.RespawnDeathMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.RespawnDeathMode"
}

### Avatar.RespawnDeathMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.RespawnDeathMode"
}

### Avatar.RespawnDeathMode.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Avatar.RespawnDeathMode"
}

### Avatar.STREAM_ID_AVATAR_BATTLE_RESULTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Avatar.STREAM_ID_AVATAR_EMPTY_BATTLE_RESULTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Avatar.STREAM_ID_CHAT_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Avatar.STREAM_ID_CHAT_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Avatar.ShotParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "gunIndexDelayed", 
    "predictShooting", 
    "shellKindIdx", 
    "sourceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### Avatar.TARGET_LOST_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "INVALID", 
    "KILLED_BY_ME", 
    "KILLED_BY_OTHERS", 
    "UNREACHABLE"
  ], 
  "bases": []
}

### Avatar.TIMER_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CRITICAL", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.TRIGGER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "AIM", 
    "AIM_AT_VEHICLE", 
    "AREA", 
    "AUTO_AIM_AT_VEHICLE", 
    "CTRL_MODE_CHANGE", 
    "CURRENT_VEHICLE_AREA", 
    "PLAYER_CONTINUOUS_BURST_START", 
    "PLAYER_CONTINUOUS_BURST_STOP", 
    "PLAYER_DETECT_ENEMY", 
    "PLAYER_DEVICE_CRITICAL", 
    "PLAYER_DISCRETE_SHOOT", 
    "PLAYER_ENTER_SPG_SNIPER_MODE", 
    "PLAYER_ENTER_SPG_STRATEGIC_MODE", 
    "PLAYER_LEAVE_SPG_MODE", 
    "PLAYER_MOVE", 
    "PLAYER_RECEIVE_DAMAGE", 
    "PLAYER_SHOT_HIT", 
    "PLAYER_SHOT_MISSED", 
    "PLAYER_TANKMAN_SHOOTED", 
    "PLAYER_USED_AOE_EQUIPMENT", 
    "PLAYER_VEHICLE_IN_FIRE", 
    "PLAYER_VEHICLE_OBSERVED", 
    "PLAYER_VEHICLE_ON_SOFT_TERRAIN", 
    "PLAYER_VEHICLE_TRACKS_DAMAGED", 
    "SHOW_TRACER", 
    "SIXTH_SENSE", 
    "SNIPER_MODE", 
    "STUN", 
    "VEHICLE_DESTROYED", 
    "VEHICLE_VISUAL_VISIBILITY_CHANGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.TeamHealthbarMechanic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getHealthPercentage", 
    "handleKey", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "updateTeamsHealthPercentage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.TeamHealthbarMechanic.getHealthPercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.TeamHealthbarMechanic"
}

### Avatar.TeamHealthbarMechanic.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.TeamHealthbarMechanic"
}

### Avatar.TeamHealthbarMechanic.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.TeamHealthbarMechanic"
}

### Avatar.TeamHealthbarMechanic.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.TeamHealthbarMechanic"
}

### Avatar.TeamHealthbarMechanic.updateTeamsHealthPercentage

- Kind: method
- Signature: (self, teamsHealthPercentage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.TeamHealthbarMechanic"
}

### Avatar.TriggersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "externalTrigger", 
    "handleKey", 
    "onBecomeNonPlayer", 
    "onBecomePlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.TriggersController.externalTrigger

- Kind: method
- Signature: (self, eventId, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.TriggersController"
}

### Avatar.TriggersController.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.TriggersController"
}

### Avatar.TriggersController.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.TriggersController"
}

### Avatar.TriggersController.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.TriggersController"
}

### Avatar.VEHICLE_HIT_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ARMOR_WITH_ZERO_DF_NOT_PIERCED_BY_PROJECTILE", 
    "ARMOR_WITH_ZERO_DF_PIERCED_BY_EXPLOSION", 
    "ARMOR_WITH_ZERO_DF_PIERCED_BY_PROJECTILE", 
    "ATTACK_IS_COMPRESSION", 
    "ATTACK_IS_DIRECT_PROJECTILE", 
    "ATTACK_IS_EXTERNAL_EXPLOSION", 
    "ATTACK_IS_RICOCHET_PROJECTILE", 
    "CHASSIS_DAMAGED_BY_EXPLOSION", 
    "CHASSIS_DAMAGED_BY_PROJECTILE", 
    "CHASSIS_DAMAGED_BY_RAMMING", 
    "DEVICE_DAMAGED_BY_EXPLOSION", 
    "DEVICE_DAMAGED_BY_PROJECTILE", 
    "DEVICE_NOT_PIERCED_BY_PROJECTILE", 
    "DEVICE_PIERCED_BY_EXPLOSION", 
    "DEVICE_PIERCED_BY_PROJECTILE", 
    "FIRE_STARTED", 
    "GUN_DAMAGED_BY_EXPLOSION", 
    "GUN_DAMAGED_BY_PROJECTILE", 
    "HAS_DESTRUCTIBLE_TARGET", 
    "IS_ANY_DAMAGE_MASK", 
    "IS_ANY_IMPACT_MASK", 
    "IS_ANY_PIERCING_BY_PROJECTILE_MASK", 
    "IS_ANY_PIERCING_DAMAGE_PROJECTILE_MASK", 
    "IS_ANY_PIERCING_MASK", 
    "IS_SHELL_HIT_TO_VEHICLE_MASK", 
    "MATERIAL_WITH_POSITIVE_DF_NOT_PIERCED_BY_PROJECTILE", 
    "MATERIAL_WITH_POSITIVE_DF_NOT_PIERCED_WITH_DAMAGE_BY_PROJECTILE", 
    "MATERIAL_WITH_POSITIVE_DF_PIERCED_BY_EXPLOSION", 
    "MATERIAL_WITH_POSITIVE_DF_PIERCED_BY_PROJECTILE", 
    "RICOCHET", 
    "STUN_STARTED", 
    "VEHICLE_KILLED", 
    "VEHICLE_WAS_DEAD_BEFORE_ATTACK", 
    "_binFlagNamesByVals"
  ], 
  "bases": [
    "constants.BIN_FLAGS"
  ]
}

### Avatar.VEHICLE_MISC_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### Avatar.VEHICLE_SETTING

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVATE_EQUIPMENT", 
    "AUTOROTATION_ENABLED", 
    "CURRENT_SHELLS", 
    "NEXT_SHELLS", 
    "RELOAD_PARTIAL_CLIP", 
    "RESET_FULL_CLIP", 
    "SIEGE_MODE_ENABLED"
  ], 
  "bases": []
}

### Avatar.VEHICLE_SIEGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### Avatar.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VEHICLE_SIEGE_STATE"
}

### Avatar.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VEHICLE_SIEGE_STATE"
}

### Avatar.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VEHICLE_SIEGE_STATE"
}

### Avatar.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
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

### Avatar.VehicleDeinitFailureException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### Avatar.VehicleHealthBroadcastListenerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "guiSessionProvider", 
    "handleKey", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onVehicleHealthChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.VehicleHealthBroadcastListenerComponent.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VehicleHealthBroadcastListenerComponent"
}

### Avatar.VehicleHealthBroadcastListenerComponent.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VehicleHealthBroadcastListenerComponent"
}

### Avatar.VehicleHealthBroadcastListenerComponent.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VehicleHealthBroadcastListenerComponent"
}

### Avatar.VehicleHealthBroadcastListenerComponent.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VehicleHealthBroadcastListenerComponent"
}

### Avatar.VehicleHealthBroadcastListenerComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VehicleHealthBroadcastListenerComponent"
}

### Avatar.VehicleHealthBroadcastListenerComponent.onVehicleHealthChanged

- Kind: method
- Signature: (self, vehicleID, newHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VehicleHealthBroadcastListenerComponent"
}

### Avatar.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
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

### Avatar.VehicleRemovalController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "handleKey", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "removeVehicle", 
    "sessionProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.VehicleRemovalController.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VehicleRemovalController"
}

### Avatar.VehicleRemovalController.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VehicleRemovalController"
}

### Avatar.VehicleRemovalController.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VehicleRemovalController"
}

### Avatar.VehicleRemovalController.removeVehicle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VehicleRemovalController"
}

### Avatar.VehiclesSpawnListStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "handleKey", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "updateSpawnList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.VehiclesSpawnListStorage.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VehiclesSpawnListStorage"
}

### Avatar.VehiclesSpawnListStorage.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VehiclesSpawnListStorage"
}

### Avatar.VehiclesSpawnListStorage.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VehiclesSpawnListStorage"
}

### Avatar.VehiclesSpawnListStorage.updateSpawnList

- Kind: method
- Signature: (self, spawnListData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VehiclesSpawnListStorage"
}

### Avatar.VideoCameraControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_VideoCameraControlMode__locationPoints", 
    "_createCamera", 
    "enable", 
    "getDesiredShotPoint", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isSelfVehicle", 
    "onPostmortemActivation", 
    "setForcedGuiControlMode", 
    "teleport", 
    "teleportByName"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._GunControlMode"
  ]
}

### Avatar.VideoCameraControlMode._createCamera

- Kind: method
- Signature: (self, cameraDataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VideoCameraControlMode"
}

### Avatar.VideoCameraControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VideoCameraControlMode"
}

### Avatar.VideoCameraControlMode.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VideoCameraControlMode"
}

### Avatar.VideoCameraControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VideoCameraControlMode"
}

### Avatar.VideoCameraControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VideoCameraControlMode"
}

### Avatar.VideoCameraControlMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VideoCameraControlMode"
}

### Avatar.VideoCameraControlMode.onPostmortemActivation

- Kind: method
- Signature: (self, eMode, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VideoCameraControlMode"
}

### Avatar.VideoCameraControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VideoCameraControlMode"
}

### Avatar.VideoCameraControlMode.teleport

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VideoCameraControlMode"
}

### Avatar.VideoCameraControlMode.teleportByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VideoCameraControlMode"
}

### Avatar.VisualScriptController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "handleKey", 
    "handleScriptEventFromServer", 
    "onBecomeNonPlayer", 
    "onBecomePlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.VisualScriptController.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VisualScriptController"
}

### Avatar.VisualScriptController.handleScriptEventFromServer

- Kind: method
- Signature: (self, eventName, params, targetAspects, eventScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VisualScriptController"
}

### Avatar.VisualScriptController.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VisualScriptController"
}

### Avatar.VisualScriptController.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.VisualScriptController"
}

### Avatar._CAPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 195, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

### Avatar._CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar._CAPS"
}

### Avatar._CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar._CAPS"
}

### Avatar._CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar._CAPS"
}

### Avatar._CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar._CAPS"
}

### Avatar._CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar._CAPS"
}

### Avatar._CRUISE_CONTROL_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BCKW100", 
    "BCKW50", 
    "FWD100", 
    "FWD25", 
    "FWD50", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar._INIT_STEPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL_STEPS_PASSED", 
    "ENTERED_WORLD", 
    "INIT_COMPLETED", 
    "PLAYER_READY", 
    "SET_PLAYER_ID", 
    "SPACE_LOADED", 
    "VEHICLE_ENTERED", 
    "WAIT_PLAYER_CHOICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar._MAX_ROTATION_SPEED_MULTIPLIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### Avatar._MAX_SPEED_MULTIPLIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### Avatar._SHOT_WAITING_MAX_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### Avatar._SHOT_WAITING_MIN_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### Avatar._SPEEDOMETER_CORRECTION_DELTA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### Avatar._boundingBoxAsVector4

- Kind: function
- Signature: (bb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar._logger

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

### Avatar.almostZero

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.chatManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "battleCommonChannelID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "playerProxy", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_ChatManager__chatActionCallbacks", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "battleTeamChannelID", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ChatManager.ChatManager"
}

### Avatar.clamp

- Kind: function
- Signature: (minVal, maxVal, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.collectTeamVoipSupport

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.computeBarrelLocalPoint

- Kind: function
- Signature: (vehDescr, turretYaw, gunPitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.decodeGunAngles

- Kind: function
- Signature: (code, pitchLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.g_offlineMapCreator

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "_OfflineMapCreator__isActive", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_OfflineMapCreator__destroyFunc", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__arenaTypeID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_OfflineMapCreator__space", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__vEntityId", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__cam", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__loadingStatus", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_OfflineMapCreator__spaceMappingId", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__waitCallback", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "OfflineMapCreator.OfflineMapCreator"
}

### Avatar.g_playerEvents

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

### Avatar.getPlayerVehicleMechanicComponent

- Kind: function
- Signature: (mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.getTypeOfCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.getVehicleShootingPositions

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.isAutoShootGun

- Kind: function
- Signature: (gun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.listToDict

- Kind: function
- Signature: (names, l)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.lrange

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
  "callable": true
}

### Avatar.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Avatar.preload

- Kind: function
- Signature: (alist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### Avatar.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Avatar.proto_getter"
}

### Avatar.unpackChunkObstacles

- Kind: function
- Signature: (obstacles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.unpackHullAimingPitch

- Kind: function
- Signature: (packedAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Avatar.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- Avatar.AimSound — DECLARES_METHOD → Avatar.AimSound.play (Runtime class dictionary)
- Avatar.AimSound — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.ArcadeControlMode — DECLARES_METHOD → Avatar.ArcadeControlMode._ArcadeControlMode__activateAlternateMode (Runtime class dictionary)
- Avatar.ArcadeControlMode — DECLARES_METHOD → Avatar.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode (Runtime class dictionary)
- Avatar.ArcadeControlMode — DECLARES_METHOD → Avatar.ArcadeControlMode._setupCamera (Runtime class dictionary)
- Avatar.ArcadeControlMode — DECLARES_METHOD → Avatar.ArcadeControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- Avatar.ArcadeControlMode — DECLARES_METHOD → Avatar.ArcadeControlMode.create (Runtime class dictionary)
- Avatar.ArcadeControlMode — DECLARES_METHOD → Avatar.ArcadeControlMode.destroy (Runtime class dictionary)
- Avatar.ArcadeControlMode — DECLARES_METHOD → Avatar.ArcadeControlMode.enable (Runtime class dictionary)
- Avatar.ArcadeControlMode — DECLARES_METHOD → Avatar.ArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- Avatar.ArcadeControlMode — DECLARES_METHOD → Avatar.ArcadeControlMode.handleMouseEvent (Runtime class dictionary)
- Avatar.ArcadeControlMode — DECLARES_METHOD → Avatar.ArcadeControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- Avatar.ArcadeControlMode — DECLARES_METHOD → Avatar.ArcadeControlMode.onMinimapClicked (Runtime class dictionary)
- Avatar.ArcadeControlMode — DECLARES_METHOD → Avatar.ArcadeControlMode.setForcedGuiControlMode (Runtime class dictionary)
- Avatar.ArcadeControlMode — DECLARES_METHOD → Avatar.ArcadeControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- Avatar.ArcadeControlMode — DECLARES_PROPERTY → Avatar.ArcadeControlMode.postmortemCamParams (Runtime property descriptor)
- Avatar.ArcadeControlMode — INHERITS → AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__activateHandling (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__createMatrix (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__deactivateHandling (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__drawDebugOutput (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__enableVoices (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getAdvancedChatCommandData (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getBaseMatrixProvider (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getBasePosition (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getControlPointPosition (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getHQMatrixProvider (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getLocationMarkerMatrixProvider (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getMatrixProvider (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getObjectivePosition (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getOriginalCommandID (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getSectorBasePosition (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getTargetMatrixProvider (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleIDByCmd (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleIDForCmdSender (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleMatrixProvider (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__isBattleRoyaleSolo (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__isEpicBattleOverviewMapScreenVisible (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onBattleCommunicationChanged (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceived (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedAttentionToPositionReply (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedCancelReply (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedCommendation (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedReply (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedSupportingAlly (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onPrivateVoiceOverBlockedReset (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onReplyFeedbackReceived (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__onStaticMarkerAdded (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__playSoundNotification (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__playSoundNotificationOnCommandReceived (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__resetDebugOutput (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling._AvatarChatKeyHandling__switchSoundFXTo (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling.handleKey (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling.onBecomeNonPlayer (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling.onBecomePlayer (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — DECLARES_METHOD → Avatar.AvatarChatKeyHandling.setKeyHandling (Runtime class dictionary)
- Avatar.AvatarChatKeyHandling — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData._AvatarEpicData__playSound (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData._AvatarEpicData__sendGlobalChatCmdIfPossible (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.enableFrontLineDevInfo (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.enteringProtectionZone (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.frontLineInformationUpdate (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.handleKey (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.leavingProtectionZone (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.onBecomeNonPlayer (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.onBecomePlayer (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.onCrewRoleFactorAndRankUpdate (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.onDestructibleDestroyed (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.onRandomReserveOffer (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.onRankUpdate (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.onSectorBaseAction (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.onSectorShooting (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.onStepRepairPointAction (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.onXPUpdated (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.protectionZoneShooting (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.showDestructibleShotResults (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.syncPurchasedAbilities (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.toggleFrontLineDevInfo (Runtime class dictionary)
- Avatar.AvatarEpicData — DECLARES_METHOD → Avatar.AvatarEpicData.welcomeToSector (Runtime class dictionary)
- Avatar.AvatarEpicData — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver._AvatarObserver__applyObserverModeChange (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver._AvatarObserver__getFPVControlMode (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver._AvatarObserver__resetFPVModeSwitching (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver._AvatarObserver__resetHighlightProperties (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver._AvatarObserver__setObserverFPVControlMode (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver._AvatarObserver__switchToObservedControlMode (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.clearObservedVehicleID (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.getObservedVehicleID (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.getObservedVehicleMatrix (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.getObservedVehicleStabilisedMatrix (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.getObservedVehicleTurretMatrix (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.getVehicleDescriptor (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.handleKey (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.isBecomeObserverAfterDeath (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.isFollowWinner (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.observerSeesAll (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.onBecomeNonPlayer (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.onBecomePlayer (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.onEnterWorld (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.onVehicleChanged (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.setRemoteCamera (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.set_isObserverFPV (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.set_remoteCamera (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.switchObserverFPV (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.updateObservedVehicleData (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_METHOD → Avatar.AvatarObserver.vehicle_onAppearanceReady (Runtime class dictionary)
- Avatar.AvatarObserver — DECLARES_PROPERTY → Avatar.AvatarObserver.isFPVModeSwitching (Runtime property descriptor)
- Avatar.AvatarObserver — DECLARES_PROPERTY → Avatar.AvatarObserver.observedVehicleData (Runtime property descriptor)
- Avatar.AvatarObserver — DECLARES_PROPERTY → Avatar.AvatarObserver.observedVehicleID (Runtime property descriptor)
- Avatar.AvatarObserver — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- Avatar.AvatarPostmortemComponent — DECLARES_METHOD → Avatar.AvatarPostmortemComponent._AvatarPostmortemComponent__applyPostMortemSettings (Runtime class dictionary)
- Avatar.AvatarPostmortemComponent — DECLARES_METHOD → Avatar.AvatarPostmortemComponent._AvatarPostmortemComponent__onSettingsSyncCompleted (Runtime class dictionary)
- Avatar.AvatarPostmortemComponent — DECLARES_METHOD → Avatar.AvatarPostmortemComponent._AvatarPostmortemComponent__setGameMode (Runtime class dictionary)
- Avatar.AvatarPostmortemComponent — DECLARES_METHOD → Avatar.AvatarPostmortemComponent.destroy (Runtime class dictionary)
- Avatar.AvatarPostmortemComponent — DECLARES_METHOD → Avatar.AvatarPostmortemComponent.getNextControlMode (Runtime class dictionary)
- Avatar.AvatarPostmortemComponent — DECLARES_METHOD → Avatar.AvatarPostmortemComponent.handleKey (Runtime class dictionary)
- Avatar.AvatarPostmortemComponent — DECLARES_METHOD → Avatar.AvatarPostmortemComponent.isPostmortemFeatureEnabled (Runtime class dictionary)
- Avatar.AvatarPostmortemComponent — DECLARES_METHOD → Avatar.AvatarPostmortemComponent.isPostmortemModificationActive (Runtime class dictionary)
- Avatar.AvatarPostmortemComponent — DECLARES_METHOD → Avatar.AvatarPostmortemComponent.isSimpleDeathCam (Runtime class dictionary)
- Avatar.AvatarPostmortemComponent — DECLARES_METHOD → Avatar.AvatarPostmortemComponent.onBecomeNonPlayer (Runtime class dictionary)
- Avatar.AvatarPostmortemComponent — DECLARES_METHOD → Avatar.AvatarPostmortemComponent.onBecomePlayer (Runtime class dictionary)
- Avatar.AvatarPostmortemComponent — DECLARES_PROPERTY → Avatar.AvatarPostmortemComponent.deadOnReconnection (Runtime property descriptor)
- Avatar.AvatarPostmortemComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.AvatarRecoveryMechanic — DECLARES_METHOD → Avatar.AvatarRecoveryMechanic._AvatarRecoveryMechanic__checkKey (Runtime class dictionary)
- Avatar.AvatarRecoveryMechanic — DECLARES_METHOD → Avatar.AvatarRecoveryMechanic._AvatarRecoveryMechanic__currentRevcoveryState (Runtime class dictionary)
- Avatar.AvatarRecoveryMechanic — DECLARES_METHOD → Avatar.AvatarRecoveryMechanic.getLastRecoveryArgs (Runtime class dictionary)
- Avatar.AvatarRecoveryMechanic — DECLARES_METHOD → Avatar.AvatarRecoveryMechanic.handleKey (Runtime class dictionary)
- Avatar.AvatarRecoveryMechanic — DECLARES_METHOD → Avatar.AvatarRecoveryMechanic.notifyCancelled (Runtime class dictionary)
- Avatar.AvatarRecoveryMechanic — DECLARES_METHOD → Avatar.AvatarRecoveryMechanic.notifyCannotStartRecovering (Runtime class dictionary)
- Avatar.AvatarRecoveryMechanic — DECLARES_METHOD → Avatar.AvatarRecoveryMechanic.onBecomeNonPlayer (Runtime class dictionary)
- Avatar.AvatarRecoveryMechanic — DECLARES_METHOD → Avatar.AvatarRecoveryMechanic.onBecomePlayer (Runtime class dictionary)
- Avatar.AvatarRecoveryMechanic — DECLARES_METHOD → Avatar.AvatarRecoveryMechanic.updateState (Runtime class dictionary)
- Avatar.AvatarRecoveryMechanic — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__applyTimeAndWeatherSettings (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__cancelWaitingForCharge (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__clearTimedOutShooting (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__controlAnotherVehicleAfteraction (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__controlAnotherVehicleWait (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__couldToggleGUIVisibility (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__createFakeCameraMatrix (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__destroyGUI (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__doCmd (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__doSetForcedGuiControlMode (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__dumpVehicleState (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__getAdditiveShotDispersionFactor (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__getBattleEventsAdditionalData (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__getDetailedVehicleDescriptor (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__getLeftTime (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__getRequestID (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__getSoundTypeForTracks (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__guiSetTargetInFocus (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__gunDamagedSound (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__initGUI (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__initGunRotator (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__isGuiCtrlModeMovingDisabled (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__isOwnBarrelUnderWater (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__makeScreenShot (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__onAction (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__onArenaPeriodChange (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__onArenaVehicleKilled (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__onInitStepCompleted (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__onSiegeStateUpdated (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__onTimedOutCharge (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__onVehicleInfoAddedForStartVisual (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__playOwnVehicleAutorotationSound (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__processVehicleAmmo (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__processVehicleEquipments (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__reloadGUI (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__reportClientStats (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__reportLag (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__setIsOnArena (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__showDamageIconAndPlaySound (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__showTimedOutShooting (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__startGUI (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__startVehicleVisual (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__startWaitingForCharge (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__startWaitingForShot (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__tryChargeCallback (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__tryShootCallback (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__updateCruiseControlPanel (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__updateVehicleSetting (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__updateVehicleStatus (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__verifyShooting (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._PlayerAvatar__waitVehicleInfoForStartVisual (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._doCmdInt (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._doCmdInt2 (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._doCmdInt2Str (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._doCmdInt3 (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._doCmdInt3Str (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._doCmdInt4 (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._doCmdIntArr (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._doCmdIntArrStrArr (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._doCmdIntStr (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._doCmdNoArgs (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._doCmdStr (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._doCmdStrArr (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._mautorepair_original_on_enter_world (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._mautorepair_original_on_leave_world (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._mod_mring_xray50m_original_on_enter_world (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._mod_mring_xray50m_original_on_leave_world (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._mtvm_original_on_enter_world (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._mtvm_original_on_leave_world (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._update (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._vegcam_original_enter (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar._vegcam_original_leave (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.activateGoodie (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.addBotToArena (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.addBotToArenaEx (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.addOrRemoveMarkerTo (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.autoAim (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.banUnbanUser (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.battleEventsSummary (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.beforeSetupUpdate (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.cancelChargeCB (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.cancelShootingCB (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.cancelWaitingForShot (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.change_rank_xp (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.controlAnotherVehicle (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.dropStopUntilFireMode (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.enableOwnVehicleAutorotation (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.enableServerAim (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.enemySPGHit (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.enemySPGShotSound (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.explodeProjectile (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.flGetAbilitiesProperties (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.getAttachedVehicleTurretMatrix (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.getForcedGuiControlModeFlags (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.getOwnVehicleHullAimingPitch (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.getOwnVehicleMatrix (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.getOwnVehiclePosition (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.getOwnVehicleShotDispersionAngle (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.getOwnVehicleSpeeds (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.getOwnVehicleStabilisedMatrix (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.getVehicleAttached (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.getVehicleDescriptor (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.handleKey (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.handleKeyEvent (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.handleVehicleCollidedVehicle (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.hasBonusCap (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.hotReloadCGF (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.initSpace (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.isForcedGuiControlMode (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.isObserver (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.isPlayerInSquad (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.isSynchronized (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.isVehicleMoving (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.isVehiclesColorized (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.killEngine (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.leaveArena (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.loadPrerequisites (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.logBattleLoadingFinished (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.logXMPPEvents (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.makeDefaultAvatarShotParams (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.makeDenunciation (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.makeVehicleMovementCommandByKeys (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.messenger_onActionByServer_chat2 (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.modifyPlayerRelations (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.moveVehicle (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.moveVehicleByCurrentKeys (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.muteSounds (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onAutoAimVehicleLost (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onBattleEvents (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onBecomeNonPlayer (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onBecomePlayer (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onCmdResponse (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onCmdResponseExt (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onCollisionWithVehicle (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onDynamicComponentCreated (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onEnterWorld (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onFrictionWithVehicle (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onIGRTypeChanged (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onKickedFromArena (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onKickedFromServer (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onLeaveWorld (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onLockTarget (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onLoginToCellFailed (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onObservedByEnemy (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onPrereqsLoaded (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onRandomEvent (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onRankUpdated (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onRepairPointAction (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onRoundFinished (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onSightPointerEnemySpotted (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onSightPointerInSectorChanged (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onSightPointerVehicleDetected (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onSpaceLoaded (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onStreamComplete (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onSwitchViewpoint (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onTokenReceived (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onUnitCallOk (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onUnitError (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.onVehicleChanged (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.physicModeChanged (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.playSoundIfNotMuted (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.predictVehicleSetting (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.prerequisites (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.processInvitations (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.projectileMover (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.receiveAccountStats (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.receiveBattleResults (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.receiveEmptyBattleResults (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.receiveNotification (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.receivePhysicsDebugInfo (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.redrawVehicleOnRespawn (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.reload (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.reloadPlans (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.replenishAmmo (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.requestAccountStats (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.requestToken (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.resetVehicleAmmo (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.selectPlayer (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.setClientReady (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.setComponentsVisibility (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.setForcedGuiControlMode (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.setIsObserver (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.setPlayerReadyToBattle (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.setProjectilesPause (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.setUpdatedGoodiesSnapshot (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.setVehicleOverturned (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.set_isGunLocked (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.set_observableTeamID (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.set_ownVehicleAuxPhysicsData (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.set_ownVehicleGear (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.set_ownVehicleHullAimingPitchPacked (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.set_playerVehicleID (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.shoot (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.shootDualGun (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.showDevelopmentInfo (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.showOtherVehicleDamagedDevices (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.showOwnVehicleHitDirection (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.showShotResults (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.showTracer (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.showVehicleDamageInfo (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.showVehicleError (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.startResurrecting (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.startWaitingForShot (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.stopSetupSelection (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.stopTracer (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.storeClientCtx (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.syncVehicleAttrs (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.targetBlur (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.targetFocus (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.teleportVehicle (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.tuneupVehicle (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.tuneupVehiclePhysics (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.update (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateArena (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateAvatarPrivateStats (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateBurnoutUnavailable (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateBurnoutWarning (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateCarriedFlagPositions (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateDeathZoneWarningNotification (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateDestroyedDevicesIsRepairing (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateDrownLevel (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateDualGunState (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateDualGunStatus (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateGunMarker (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateIsOtherVehicleDamagedDevicesVisible (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateMultiGunCollisions (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateOverturnLevel (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updatePersonalDeathZoneWarningNotification (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateQuestProgress (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateResourceAmount (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateSiegeStateStatus (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateTargetVehicleID (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateTargetingInfo (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateVehicleAmmo (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateVehicleAmmoStates (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateVehicleClipReloadTime (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateVehicleDeathZoneTimer (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateVehicleDestroyTimer (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateVehicleGunReloadTime (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateVehicleHealth (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateVehicleOptionalDeviceStatus (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateVehicleQuickShellChanger (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateVehicleSetting (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.updateVehicleSettings (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.userSeesWorld (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.vehicle_onAppearanceReady (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.vehicle_onLeaveWorld (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.verifyShooting (Runtime class dictionary)
- Avatar.Avatar — DECLARES_METHOD → Avatar.Avatar.waitForPlayerChoice (Runtime class dictionary)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.aimingInfo (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.autoAimVehicle (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.canMakeDualShot (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.consistentMatrices (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.deviceStates (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.fireInVehicle (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.followTeamID (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.inCharge (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.initCompleted (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.isDisableRespawnMode (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.isOnArena (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.isOwnBarrelUnderWater (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.isSimulationSceneActive (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.isVehicleAlive (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.isVehicleDrowning (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.isVehicleOverturned (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.isWaitingForShot (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.magneticAutoAimTags (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.target (Runtime property descriptor)
- Avatar.Avatar — DECLARES_PROPERTY → Avatar.Avatar.vehicles (Runtime property descriptor)
- Avatar.Avatar — INHERITS → BigWorld.Entity (Runtime class __bases__)
- Avatar.Avatar — INHERITS → ClientChat.ClientChat (Runtime class __bases__)
- Avatar.Avatar — INHERITS → avatar_components.AvatarObserver.AvatarObserver (Runtime class __bases__)
- Avatar.Avatar — INHERITS → avatar_components.CombatEquipmentManager.CombatEquipmentManager (Runtime class __bases__)
- Avatar.Avatar — INHERITS → avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage (Runtime class __bases__)
- Avatar.Avatar — INHERITS → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling (Runtime class __bases__)
- Avatar.Avatar — INHERITS → avatar_components.avatar_epic_data.AvatarEpicData (Runtime class __bases__)
- Avatar.Avatar — INHERITS → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent (Runtime class __bases__)
- Avatar.Avatar — INHERITS → avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic (Runtime class __bases__)
- Avatar.Avatar — INHERITS → avatar_components.team_healthbar_mechanic.TeamHealthbarMechanic (Runtime class __bases__)
- Avatar.Avatar — INHERITS → avatar_components.triggers_controller.TriggersController (Runtime class __bases__)
- Avatar.Avatar — INHERITS → avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent (Runtime class __bases__)
- Avatar.Avatar — INHERITS → avatar_components.vehicle_removal_controller.VehicleRemovalController (Runtime class __bases__)
- Avatar.Avatar — INHERITS → avatar_components.visual_script_controller.VisualScriptController (Runtime class __bases__)
- Avatar.BATTLE_VIEW_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers._initFromConfig (Runtime class dictionary)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers._initFromDescr (Runtime class dictionary)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers.descr (Runtime class dictionary)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers.domain (Runtime class dictionary)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers.get (Runtime class dictionary)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers.getConstantsModification (Runtime class dictionary)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers.getVehicleModification (Runtime class dictionary)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers.haveDomain (Runtime class dictionary)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers.haveScope (Runtime class dictionary)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers.id (Runtime class dictionary)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers.retrieveDescr (Runtime class dictionary)
- Avatar.BattleModifiers — DECLARES_METHOD → Avatar.BattleModifiers.scope (Runtime class dictionary)
- Avatar.BattleModifiers — INHERITS → battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- Avatar.BattleModifiers — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- Avatar.BattleParams — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- Avatar.BattleSessionSetup — DECLARES_METHOD → Avatar.BattleSessionSetup.clear (Runtime class dictionary)
- Avatar.BattleSessionSetup — DECLARES_METHOD → Avatar.BattleSessionSetup.registerArenaCtrl (Runtime class dictionary)
- Avatar.BattleSessionSetup — DECLARES_METHOD → Avatar.BattleSessionSetup.registerViewComponentsCtrl (Runtime class dictionary)
- Avatar.BattleSessionSetup — DECLARES_PROPERTY → Avatar.BattleSessionSetup.arenaDP (Runtime property descriptor)
- Avatar.BattleSessionSetup — DECLARES_PROPERTY → Avatar.BattleSessionSetup.arenaEntity (Runtime property descriptor)
- Avatar.BattleSessionSetup — DECLARES_PROPERTY → Avatar.BattleSessionSetup.arenaVisitor (Runtime property descriptor)
- Avatar.BattleSessionSetup — DECLARES_PROPERTY → Avatar.BattleSessionSetup.battleCtx (Runtime property descriptor)
- Avatar.BattleSessionSetup — DECLARES_PROPERTY → Avatar.BattleSessionSetup.isReplayPlaying (Runtime property descriptor)
- Avatar.BattleSessionSetup — DECLARES_PROPERTY → Avatar.BattleSessionSetup.isReplayRecording (Runtime property descriptor)
- Avatar.BattleSessionSetup — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.CANT_SHOOT_ERROR — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.CallbackDataNames — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat._ClientChat__baseChannelChatCommand (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat._ClientChat__baseChatCommand (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat._ClientChat__baseInviteCommand (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat._ClientChat__dataTimeProcessor (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat._ClientChat__getChatActionCallbacks (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat._ClientChat__inviteDataTimeProcessor (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat._ClientChat__onReceiveInvite (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat._ClientChat__receiveStreamedData (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat._ClientChat__systemMessageTimeProcessor (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat._processChatError (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.acceptPrebattleInvite (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.acquireRequestID (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.addFriend (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.addIgnored (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.broadcast (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.createBarterInvite (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.createChatChannel (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.createPrebattleInvite (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.createPrivate (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.destroyChatChannel (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.enterChat (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.findChatChannels (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.findUsers (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.getActiveInvites (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.getArchiveInvites (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.getChannelInfoById (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.leaveChat (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.logVivoxLogin (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.onChatAction (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.onChatActionFailure (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.rejectInvite (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.removeFriend (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.removeIgnored (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.requestChatChannelMembers (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.requestChatChannelMembersCount (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.requestFriendStatus (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.requestLastSysMessages (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.requestSystemChatChannels (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.requestUsersRoster (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.requestVOIPCredentials (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.sendChannelChatCommand (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.setChatActionsCallbacks (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.subscribeChatAction (Runtime class dictionary)
- Avatar.ClientChat — DECLARES_METHOD → Avatar.ClientChat.unsubscribeChatAction (Runtime class dictionary)
- Avatar.ClientChat — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.ClientVisibilityFlags — DECLARES_METHOD → Avatar.ClientVisibilityFlags.updateSpaceVisibility (Runtime class dictionary)
- Avatar.ClientVisibilityFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager._CombatEquipmentManager__calcBombsDistribution (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager._CombatEquipmentManager__delayedAreaDestroy (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager._CombatEquipmentManager__showMarkerCallback (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager._CombatEquipmentManager__triggerOnCombatEquipmentShot (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager.createEquipmentSelectedArea (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager.handleKey (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager.onBecomeNonPlayer (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager.onBecomePlayer (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager.onCombatEquipmentShotLaunched (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager.onSmoke (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager.setEquipmentApplicationPoint (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager.setGUIVisible (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager.setVFXVisible (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager.showCarpetBombing (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager.showHittingArea (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager.testArtyStrike (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_METHOD → Avatar.CombatEquipmentManager.updatePlaneTrajectory (Runtime class dictionary)
- Avatar.CombatEquipmentManager — DECLARES_PROPERTY → Avatar.CombatEquipmentManager.lastSmokeInfo (Runtime property descriptor)
- Avatar.CombatEquipmentManager — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.DROWN_WARNING_LEVEL — DECLARES_METHOD → Avatar.DROWN_WARNING_LEVEL.isDrowning (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode._DeathFreeCamMode__changeVehicle (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode._DeathFreeCamMode__getAliveAllies (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode._DeathFreeCamMode__onMarkersManagerMarkersCreated (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode._DeathFreeCamMode__onRespawnInfoUpdated (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode._DeathFreeCamMode__onVehicleFeedbackReceived (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode._createCamera (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode._raycastToTarget (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode.canObserveVehicle (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode.destroy (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode.disable (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode.enable (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode.getVehicleFollowTarget (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode.handleKeyEvent (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode.isAttachedOnVehicle (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode.isSelfVehicle (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode.onSwitchViewpoint (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode.overridePose (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode.selectPlayer (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode.setForcedGuiControlMode (Runtime class dictionary)
- Avatar.DeathFreeCamMode — DECLARES_METHOD → Avatar.DeathFreeCamMode.showFreeCamHints (Runtime class dictionary)
- Avatar.DeathFreeCamMode — INHERITS → AvatarInputHandler.control_modes.VideoCameraControlMode (Runtime class __bases__)
- Avatar.DeathFreeCamMode — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- Avatar.DeathZoneTimerViewState — DECLARES_METHOD → Avatar.DeathZoneTimerViewState.makeCloseAllState (Runtime class dictionary)
- Avatar.DeathZoneTimerViewState — DECLARES_METHOD → Avatar.DeathZoneTimerViewState.makeCloseTimerState (Runtime class dictionary)
- Avatar.DeathZoneTimerViewState — DECLARES_METHOD → Avatar.DeathZoneTimerViewState.needToCloseAll (Runtime class dictionary)
- Avatar.DeathZoneTimerViewState — DECLARES_METHOD → Avatar.DeathZoneTimerViewState.needToCloseTimer (Runtime class dictionary)
- Avatar.DeathZoneTimerViewState — DECLARES_METHOD → Avatar.DeathZoneTimerViewState.needToShow (Runtime class dictionary)
- Avatar.DeathZoneTimerViewState — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.DebugLine — DECLARES_METHOD → Avatar.DebugLine._setThickness (Runtime class dictionary)
- Avatar.DebugLine — DECLARES_METHOD → Avatar.DebugLine.set (Runtime class dictionary)
- Avatar.DebugLine — DECLARES_PROPERTY → Avatar.DebugLine.thickness (Runtime property descriptor)
- Avatar.DebugLine — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.DestroyTimerViewState — DECLARES_METHOD → Avatar.DestroyTimerViewState.makeCloseAllState (Runtime class dictionary)
- Avatar.DestroyTimerViewState — DECLARES_METHOD → Avatar.DestroyTimerViewState.makeCloseTimerState (Runtime class dictionary)
- Avatar.DestroyTimerViewState — DECLARES_METHOD → Avatar.DestroyTimerViewState.needToCloseAll (Runtime class dictionary)
- Avatar.DestroyTimerViewState — DECLARES_METHOD → Avatar.DestroyTimerViewState.needToCloseTimer (Runtime class dictionary)
- Avatar.DestroyTimerViewState — DECLARES_METHOD → Avatar.DestroyTimerViewState.needToShow (Runtime class dictionary)
- Avatar.DestroyTimerViewState — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.ENTITY_IN_FOCUS_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.EPIC_SOUND — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.FilterLagEmulator — DECLARES_METHOD → Avatar.FilterLagEmulator._FilterLagEmulator__onCallback (Runtime class dictionary)
- Avatar.FilterLagEmulator — DECLARES_METHOD → Avatar.FilterLagEmulator.click (Runtime class dictionary)
- Avatar.FilterLagEmulator — DECLARES_METHOD → Avatar.FilterLagEmulator.start (Runtime class dictionary)
- Avatar.FilterLagEmulator — DECLARES_METHOD → Avatar.FilterLagEmulator.stop (Runtime class dictionary)
- Avatar.FilterLagEmulator — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.GUI_CTRL_MODE_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.attachCursor (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.changeSpace (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.createBattle (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.createLobby (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.destroyBattle (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.destroyLobby (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.detachCursor (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.fini (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.getApp (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.getAppStateID (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.getDefBattleApp (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.getSpaceID (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.getWaitingWorker (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.handleKey (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.init (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.showLobby (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.switchAccountEntity (Runtime class dictionary)
- Avatar.IAppLoader — DECLARES_METHOD → Avatar.IAppLoader.syncCursor (Runtime class dictionary)
- Avatar.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.IBattleDynamicObjectsCache — DECLARES_METHOD → Avatar.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- Avatar.IBattleDynamicObjectsCache — DECLARES_METHOD → Avatar.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- Avatar.IBattleDynamicObjectsCache — DECLARES_METHOD → Avatar.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- Avatar.IBattleDynamicObjectsCache — DECLARES_METHOD → Avatar.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- Avatar.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.exit (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.getCtx (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.start (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.stop (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_METHOD → Avatar.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- Avatar.IBattleSessionProvider — DECLARES_PROPERTY → Avatar.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- Avatar.IBattleSessionProvider — DECLARES_PROPERTY → Avatar.IBattleSessionProvider.battleCache (Runtime property descriptor)
- Avatar.IBattleSessionProvider — DECLARES_PROPERTY → Avatar.IBattleSessionProvider.dynamic (Runtime property descriptor)
- Avatar.IBattleSessionProvider — DECLARES_PROPERTY → Avatar.IBattleSessionProvider.invitations (Runtime property descriptor)
- Avatar.IBattleSessionProvider — DECLARES_PROPERTY → Avatar.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- Avatar.IBattleSessionProvider — DECLARES_PROPERTY → Avatar.IBattleSessionProvider.shared (Runtime property descriptor)
- Avatar.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.IConnectionManager — DECLARES_METHOD → Avatar.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- Avatar.IConnectionManager — DECLARES_METHOD → Avatar.IConnectionManager.disconnect (Runtime class dictionary)
- Avatar.IConnectionManager — DECLARES_METHOD → Avatar.IConnectionManager.initiateConnection (Runtime class dictionary)
- Avatar.IConnectionManager — DECLARES_METHOD → Avatar.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- Avatar.IConnectionManager — DECLARES_METHOD → Avatar.IConnectionManager.isConnected (Runtime class dictionary)
- Avatar.IConnectionManager — DECLARES_METHOD → Avatar.IConnectionManager.isDisconnected (Runtime class dictionary)
- Avatar.IConnectionManager — DECLARES_METHOD → Avatar.IConnectionManager.isStandalone (Runtime class dictionary)
- Avatar.IConnectionManager — DECLARES_METHOD → Avatar.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- Avatar.IConnectionManager — DECLARES_METHOD → Avatar.IConnectionManager.setLastLogin (Runtime class dictionary)
- Avatar.IConnectionManager — DECLARES_METHOD → Avatar.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- Avatar.IConnectionManager — DECLARES_METHOD → Avatar.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- Avatar.IConnectionManager — DECLARES_PROPERTY → Avatar.IConnectionManager.areaID (Runtime property descriptor)
- Avatar.IConnectionManager — DECLARES_PROPERTY → Avatar.IConnectionManager.availableHosts (Runtime property descriptor)
- Avatar.IConnectionManager — DECLARES_PROPERTY → Avatar.IConnectionManager.connectionMethod (Runtime property descriptor)
- Avatar.IConnectionManager — DECLARES_PROPERTY → Avatar.IConnectionManager.databaseID (Runtime property descriptor)
- Avatar.IConnectionManager — DECLARES_PROPERTY → Avatar.IConnectionManager.lastLoginName (Runtime property descriptor)
- Avatar.IConnectionManager — DECLARES_PROPERTY → Avatar.IConnectionManager.loginName (Runtime property descriptor)
- Avatar.IConnectionManager — DECLARES_PROPERTY → Avatar.IConnectionManager.peripheryID (Runtime property descriptor)
- Avatar.IConnectionManager — DECLARES_PROPERTY → Avatar.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- Avatar.IConnectionManager — DECLARES_PROPERTY → Avatar.IConnectionManager.serverUserName (Runtime property descriptor)
- Avatar.IConnectionManager — DECLARES_PROPERTY → Avatar.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- Avatar.IConnectionManager — DECLARES_PROPERTY → Avatar.IConnectionManager.url (Runtime property descriptor)
- Avatar.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.clear (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.getBattlesCount (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.getCredentials (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.getGuiCtx (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.getPeripheryName (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.getRegionCode (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.getServerSettings (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.isAccountComplete (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.setAccountComplete (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.setCredentials (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.setServerSettings (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.update (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_METHOD → Avatar.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- Avatar.ILobbyContext — DECLARES_PROPERTY → Avatar.ILobbyContext.collectUiStats (Runtime property descriptor)
- Avatar.ILobbyContext — DECLARES_PROPERTY → Avatar.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- Avatar.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.ISettingsCore — DECLARES_METHOD → Avatar.ISettingsCore.applySetting (Runtime class dictionary)
- Avatar.ISettingsCore — DECLARES_METHOD → Avatar.ISettingsCore.applySettings (Runtime class dictionary)
- Avatar.ISettingsCore — DECLARES_METHOD → Avatar.ISettingsCore.applyStorages (Runtime class dictionary)
- Avatar.ISettingsCore — DECLARES_METHOD → Avatar.ISettingsCore.clear (Runtime class dictionary)
- Avatar.ISettingsCore — DECLARES_METHOD → Avatar.ISettingsCore.clearStorages (Runtime class dictionary)
- Avatar.ISettingsCore — DECLARES_METHOD → Avatar.ISettingsCore.confirmChanges (Runtime class dictionary)
- Avatar.ISettingsCore — DECLARES_METHOD → Avatar.ISettingsCore.fini (Runtime class dictionary)
- Avatar.ISettingsCore — DECLARES_METHOD → Avatar.ISettingsCore.getApplyMethod (Runtime class dictionary)
- Avatar.ISettingsCore — DECLARES_METHOD → Avatar.ISettingsCore.getSetting (Runtime class dictionary)
- Avatar.ISettingsCore — DECLARES_METHOD → Avatar.ISettingsCore.init (Runtime class dictionary)
- Avatar.ISettingsCore — DECLARES_METHOD → Avatar.ISettingsCore.isSettingChanged (Runtime class dictionary)
- Avatar.ISettingsCore — DECLARES_METHOD → Avatar.ISettingsCore.packSettings (Runtime class dictionary)
- Avatar.ISettingsCore — DECLARES_METHOD → Avatar.ISettingsCore.previewSetting (Runtime class dictionary)
- Avatar.ISettingsCore — DECLARES_METHOD → Avatar.ISettingsCore.revertSettings (Runtime class dictionary)
- Avatar.ISettingsCore — DECLARES_METHOD → Avatar.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- Avatar.ISettingsCore — DECLARES_METHOD → Avatar.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- Avatar.ISettingsCore — DECLARES_PROPERTY → Avatar.ISettingsCore.interfaceScale (Runtime property descriptor)
- Avatar.ISettingsCore — DECLARES_PROPERTY → Avatar.ISettingsCore.isReady (Runtime property descriptor)
- Avatar.ISettingsCore — DECLARES_PROPERTY → Avatar.ISettingsCore.options (Runtime property descriptor)
- Avatar.ISettingsCore — DECLARES_PROPERTY → Avatar.ISettingsCore.serverSettings (Runtime property descriptor)
- Avatar.ISettingsCore — DECLARES_PROPERTY → Avatar.ISettingsCore.storages (Runtime property descriptor)
- Avatar.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.IStatisticsCollector — DECLARES_METHOD → Avatar.IStatisticsCollector.fini (Runtime class dictionary)
- Avatar.IStatisticsCollector — DECLARES_METHOD → Avatar.IStatisticsCollector.getSessionData (Runtime class dictionary)
- Avatar.IStatisticsCollector — DECLARES_METHOD → Avatar.IStatisticsCollector.getStatistics (Runtime class dictionary)
- Avatar.IStatisticsCollector — DECLARES_METHOD → Avatar.IStatisticsCollector.init (Runtime class dictionary)
- Avatar.IStatisticsCollector — DECLARES_METHOD → Avatar.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- Avatar.IStatisticsCollector — DECLARES_METHOD → Avatar.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- Avatar.IStatisticsCollector — DECLARES_METHOD → Avatar.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- Avatar.IStatisticsCollector — DECLARES_METHOD → Avatar.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- Avatar.IStatisticsCollector — DECLARES_METHOD → Avatar.IStatisticsCollector.reset (Runtime class dictionary)
- Avatar.IStatisticsCollector — DECLARES_METHOD → Avatar.IStatisticsCollector.start (Runtime class dictionary)
- Avatar.IStatisticsCollector — DECLARES_METHOD → Avatar.IStatisticsCollector.stop (Runtime class dictionary)
- Avatar.IStatisticsCollector — DECLARES_PROPERTY → Avatar.IStatisticsCollector.update (Runtime property descriptor)
- Avatar.IStatisticsCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__displayKillCamAnimationEffects (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__enableEdgeDrawing (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__fadeAndLeaveKillCam (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__fadeAndPrepareKillCamData (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__fadeScreen (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__forceExitKillCamScene (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__initializeSimulationData (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__isDistanceFarEnough (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__notifyKillCamCtrl (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__onAllVehiclesLoaded (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__onArenaPeriodChanged (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__onRespawnInfoUpdate (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__onSwitchToPostmortem (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__onVehicleAnimationFinished (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__onVehicleRespawn (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__pauseResumeChanged (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__prepareAnimationsAndCam (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__setBlackScreen (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__simulatedSceneEnded (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__skipKillCam (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__startBlackScreen (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__startKillCamSimulation (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__startScreenFade (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._KillCamMode__stopParticlesAfterShot (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._canSkipKillCamera (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._checkSimulationAvailability (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._handleModeExecution (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._leaveMode (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._switchToCtrlMode (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode._validateRawSimulationData (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode.create (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode.destroy (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode.disable (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode.enable (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode.handleKeyEvent (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode.handleMouseEvent (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode.handleReplayKeyEvent (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode.isSelfVehicle (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_METHOD → Avatar.KillCamMode.togglePauseKillCam (Runtime class dictionary)
- Avatar.KillCamMode — DECLARES_PROPERTY → Avatar.KillCamMode._KillCamMode__isRicochet (Runtime property descriptor)
- Avatar.KillCamMode — INHERITS → AvatarInputHandler.kill_cam_modes.KillModeBase (Runtime class __bases__)
- Avatar.LookAtKillerMode — DECLARES_METHOD → Avatar.LookAtKillerMode._LookAtKillerMode__handleCameraRotation (Runtime class dictionary)
- Avatar.LookAtKillerMode — DECLARES_METHOD → Avatar.LookAtKillerMode._LookAtKillerMode__handleLookAtKillerFlow (Runtime class dictionary)
- Avatar.LookAtKillerMode — DECLARES_METHOD → Avatar.LookAtKillerMode._LookAtKillerMode__startCameraRotation (Runtime class dictionary)
- Avatar.LookAtKillerMode — DECLARES_METHOD → Avatar.LookAtKillerMode._handleModeExecution (Runtime class dictionary)
- Avatar.LookAtKillerMode — DECLARES_METHOD → Avatar.LookAtKillerMode._leaveMode (Runtime class dictionary)
- Avatar.LookAtKillerMode — INHERITS → AvatarInputHandler.kill_cam_modes.KillModeBase (Runtime class __bases__)
- Avatar.MOVEMENT_FLAGS — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.Milestones — INHERITS → __builtin__.str (Runtime class __bases__)
- Avatar.Milestones — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- Avatar.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__clearTimedOutShooting (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__destroyGUI (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__doCmd (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__dumpVehicleState (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__getLeftTime (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__getRequestID (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__gunDamagedSound (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__initGUI (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__initGunRotator (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__makeScreenShot (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__onAction (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__onArenaPeriodChange (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__onInitStepCompleted (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__onTimedOutCharge (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__processVehicleAmmo (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__processVehicleEquipments (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__reloadGUI (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__reportClientStats (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__reportLag (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__setIsOnArena (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__showTimedOutShooting (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__startGUI (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__startVehicleVisual (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__startWaitingForCharge (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__startWaitingForShot (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__tryChargeCallback (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__tryShootCallback (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__updateVehicleSetting (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__updateVehicleStatus (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__verifyShooting (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._doCmdInt (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._doCmdInt2 (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._doCmdInt2Str (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._doCmdInt3 (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._doCmdInt3Str (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._doCmdInt4 (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._doCmdIntArr (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._doCmdIntArrStrArr (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._doCmdIntStr (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._doCmdNoArgs (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._doCmdStr (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._doCmdStrArr (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._mautorepair_original_on_enter_world (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._mautorepair_original_on_leave_world (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._mod_mring_xray50m_original_on_enter_world (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._mod_mring_xray50m_original_on_leave_world (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._mtvm_original_on_enter_world (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._mtvm_original_on_leave_world (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._update (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._vegcam_original_enter (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar._vegcam_original_leave (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.activateGoodie (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.addBotToArena (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.addBotToArenaEx (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.addOrRemoveMarkerTo (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.autoAim (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.banUnbanUser (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.battleEventsSummary (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.beforeSetupUpdate (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.cancelChargeCB (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.cancelShootingCB (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.cancelWaitingForShot (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.change_rank_xp (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.controlAnotherVehicle (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.dropStopUntilFireMode (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.enableOwnVehicleAutorotation (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.enableServerAim (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.enemySPGHit (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.enemySPGShotSound (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.explodeProjectile (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.flGetAbilitiesProperties (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.getAttachedVehicleTurretMatrix (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.getForcedGuiControlModeFlags (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.getOwnVehicleHullAimingPitch (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.getOwnVehicleMatrix (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.getOwnVehiclePosition (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.getOwnVehicleShotDispersionAngle (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.getOwnVehicleSpeeds (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.getOwnVehicleStabilisedMatrix (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.getVehicleAttached (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.getVehicleDescriptor (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.handleKey (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.handleKeyEvent (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.handleVehicleCollidedVehicle (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.hasBonusCap (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.hotReloadCGF (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.initSpace (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.isForcedGuiControlMode (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.isObserver (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.isPlayerInSquad (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.isSynchronized (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.isVehicleMoving (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.isVehiclesColorized (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.killEngine (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.leaveArena (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.loadPrerequisites (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.logBattleLoadingFinished (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.logXMPPEvents (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.makeDefaultAvatarShotParams (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.makeDenunciation (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.makeVehicleMovementCommandByKeys (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.messenger_onActionByServer_chat2 (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.modifyPlayerRelations (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.moveVehicle (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.moveVehicleByCurrentKeys (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.muteSounds (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onAutoAimVehicleLost (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onBattleEvents (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onBecomeNonPlayer (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onBecomePlayer (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onCmdResponse (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onCmdResponseExt (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onCollisionWithVehicle (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onDynamicComponentCreated (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onEnterWorld (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onFrictionWithVehicle (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onIGRTypeChanged (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onKickedFromArena (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onKickedFromServer (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onLeaveWorld (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onLockTarget (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onLoginToCellFailed (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onObservedByEnemy (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onPrereqsLoaded (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onRandomEvent (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onRankUpdated (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onRepairPointAction (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onRoundFinished (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onSightPointerEnemySpotted (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onSightPointerInSectorChanged (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onSightPointerVehicleDetected (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onSpaceLoaded (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onStreamComplete (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onSwitchViewpoint (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onTokenReceived (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onUnitCallOk (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onUnitError (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.onVehicleChanged (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.physicModeChanged (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.playSoundIfNotMuted (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.predictVehicleSetting (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.prerequisites (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.processInvitations (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.projectileMover (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.receiveAccountStats (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.receiveBattleResults (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.receiveEmptyBattleResults (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.receiveNotification (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.receivePhysicsDebugInfo (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.redrawVehicleOnRespawn (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.reload (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.reloadPlans (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.replenishAmmo (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.requestAccountStats (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.requestToken (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.resetVehicleAmmo (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.selectPlayer (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.setClientReady (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.setComponentsVisibility (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.setForcedGuiControlMode (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.setIsObserver (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.setPlayerReadyToBattle (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.setProjectilesPause (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.setUpdatedGoodiesSnapshot (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.setVehicleOverturned (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.set_isGunLocked (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.set_observableTeamID (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.set_ownVehicleAuxPhysicsData (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.set_ownVehicleGear (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.set_ownVehicleHullAimingPitchPacked (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.set_playerVehicleID (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.shoot (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.shootDualGun (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.showDevelopmentInfo (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.showOtherVehicleDamagedDevices (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.showOwnVehicleHitDirection (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.showShotResults (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.showTracer (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.showVehicleDamageInfo (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.showVehicleError (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.startResurrecting (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.startWaitingForShot (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.stopSetupSelection (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.stopTracer (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.storeClientCtx (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.syncVehicleAttrs (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.targetBlur (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.targetFocus (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.teleportVehicle (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.tuneupVehicle (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.tuneupVehiclePhysics (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.update (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateArena (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateAvatarPrivateStats (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateBurnoutUnavailable (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateBurnoutWarning (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateCarriedFlagPositions (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateDeathZoneWarningNotification (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateDestroyedDevicesIsRepairing (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateDrownLevel (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateDualGunState (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateDualGunStatus (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateGunMarker (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateMultiGunCollisions (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateOverturnLevel (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updatePersonalDeathZoneWarningNotification (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateQuestProgress (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateResourceAmount (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateSiegeStateStatus (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateTargetVehicleID (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateTargetingInfo (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateVehicleAmmo (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateVehicleAmmoStates (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateVehicleClipReloadTime (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateVehicleDeathZoneTimer (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateVehicleDestroyTimer (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateVehicleGunReloadTime (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateVehicleHealth (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateVehicleOptionalDeviceStatus (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateVehicleQuickShellChanger (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateVehicleSetting (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.updateVehicleSettings (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.userSeesWorld (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.vehicle_onAppearanceReady (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.vehicle_onLeaveWorld (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.verifyShooting (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_METHOD → Avatar.PlayerAvatar.waitForPlayerChoice (Runtime class dictionary)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.aimingInfo (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.autoAimVehicle (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.canMakeDualShot (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.consistentMatrices (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.deviceStates (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.fireInVehicle (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.followTeamID (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.inCharge (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.initCompleted (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.isDisableRespawnMode (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.isOnArena (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.isOwnBarrelUnderWater (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.isSimulationSceneActive (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.isVehicleAlive (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.isVehicleDrowning (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.isVehicleOverturned (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.isWaitingForShot (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.magneticAutoAimTags (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.target (Runtime property descriptor)
- Avatar.PlayerAvatar — DECLARES_PROPERTY → Avatar.PlayerAvatar.vehicles (Runtime property descriptor)
- Avatar.PlayerAvatar — INHERITS → BigWorld.Entity (Runtime class __bases__)
- Avatar.PlayerAvatar — INHERITS → ClientChat.ClientChat (Runtime class __bases__)
- Avatar.PlayerAvatar — INHERITS → avatar_components.AvatarObserver.AvatarObserver (Runtime class __bases__)
- Avatar.PlayerAvatar — INHERITS → avatar_components.CombatEquipmentManager.CombatEquipmentManager (Runtime class __bases__)
- Avatar.PlayerAvatar — INHERITS → avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage (Runtime class __bases__)
- Avatar.PlayerAvatar — INHERITS → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling (Runtime class __bases__)
- Avatar.PlayerAvatar — INHERITS → avatar_components.avatar_epic_data.AvatarEpicData (Runtime class __bases__)
- Avatar.PlayerAvatar — INHERITS → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent (Runtime class __bases__)
- Avatar.PlayerAvatar — INHERITS → avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic (Runtime class __bases__)
- Avatar.PlayerAvatar — INHERITS → avatar_components.team_healthbar_mechanic.TeamHealthbarMechanic (Runtime class __bases__)
- Avatar.PlayerAvatar — INHERITS → avatar_components.triggers_controller.TriggersController (Runtime class __bases__)
- Avatar.PlayerAvatar — INHERITS → avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent (Runtime class __bases__)
- Avatar.PlayerAvatar — INHERITS → avatar_components.vehicle_removal_controller.VehicleRemovalController (Runtime class __bases__)
- Avatar.PlayerAvatar — INHERITS → avatar_components.visual_script_controller.VisualScriptController (Runtime class __bases__)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__canSwitchVehicle (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__connectToArena (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__disconnectFromArena (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__doPreBind (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__fakeSwitchToVehicle (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__finishCameraTransition (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__getCameraTransitionDuration (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__getInitialVehicleID (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__getValidVehicleID (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__getVehicleMatrix (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__handleVehicleChange (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__hasCameraTransitionDuration (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__isVehicleSwitchFailed (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__onArenaVehicleKilled (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__onPeriodChange (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__onRespawnInfoUpdated (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__onVehicleFeedbackReceived (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__onVehicleLeaveWorld (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__processRespawn (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__resetSwitchType (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__setCurrentVehicleID (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__startPostmortemDelay (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__switch (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__switchToVehicle (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__switchToViewpoint (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._PostMortemControlMode__transitionToCurrentVehicle (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._destroyPostmortemDelay (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._isPostmortemDelayEnabled (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._onMatrixBound (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._onPostmortemDelayStart (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._onPostmortemDelayStop (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode._switchToCtrlMode (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode.create (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode.destroy (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode.disable (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode.enable (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode.getIsPostmortemDelayEnabled (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode.handleKeyEvent (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode.handleMouseEvent (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode.isSelfVehicle (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode.onRecreateDevice (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode.onSwitchViewpoint (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode.prerequisites (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode.selectPlayer (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode.selectViewPoint (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode.setGUIVisible (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_METHOD → Avatar.PostMortemControlMode.setIsPostmortemDelayEnabled (Runtime class dictionary)
- Avatar.PostMortemControlMode — DECLARES_PROPERTY → Avatar.PostMortemControlMode.aimingMode (Runtime property descriptor)
- Avatar.PostMortemControlMode — DECLARES_PROPERTY → Avatar.PostMortemControlMode.altTargetMode (Runtime property descriptor)
- Avatar.PostMortemControlMode — DECLARES_PROPERTY → Avatar.PostMortemControlMode.camera (Runtime property descriptor)
- Avatar.PostMortemControlMode — DECLARES_PROPERTY → Avatar.PostMortemControlMode.curPostmortemDelay (Runtime property descriptor)
- Avatar.PostMortemControlMode — DECLARES_PROPERTY → Avatar.PostMortemControlMode.curVehicleID (Runtime property descriptor)
- Avatar.PostMortemControlMode — DECLARES_PROPERTY → Avatar.PostMortemControlMode.isEnabled (Runtime property descriptor)
- Avatar.PostMortemControlMode — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- Avatar.PostMortemControlMode — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- Avatar.RangeStreamIDCallbacks — DECLARES_METHOD → Avatar.RangeStreamIDCallbacks._RangeStreamIDCallbacks__getKeySequence (Runtime class dictionary)
- Avatar.RangeStreamIDCallbacks — DECLARES_METHOD → Avatar.RangeStreamIDCallbacks.addRangeCallback (Runtime class dictionary)
- Avatar.RangeStreamIDCallbacks — DECLARES_METHOD → Avatar.RangeStreamIDCallbacks.clear (Runtime class dictionary)
- Avatar.RangeStreamIDCallbacks — DECLARES_METHOD → Avatar.RangeStreamIDCallbacks.delRangeCallback (Runtime class dictionary)
- Avatar.RangeStreamIDCallbacks — DECLARES_METHOD → Avatar.RangeStreamIDCallbacks.getCallbackForStreamID (Runtime class dictionary)
- Avatar.RangeStreamIDCallbacks — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.RespawnDeathMode — DECLARES_METHOD → Avatar.RespawnDeathMode.create (Runtime class dictionary)
- Avatar.RespawnDeathMode — DECLARES_METHOD → Avatar.RespawnDeathMode.destroy (Runtime class dictionary)
- Avatar.RespawnDeathMode — DECLARES_METHOD → Avatar.RespawnDeathMode.disable (Runtime class dictionary)
- Avatar.RespawnDeathMode — DECLARES_METHOD → Avatar.RespawnDeathMode.enable (Runtime class dictionary)
- Avatar.RespawnDeathMode — DECLARES_METHOD → Avatar.RespawnDeathMode.handleMouseEvent (Runtime class dictionary)
- Avatar.RespawnDeathMode — DECLARES_PROPERTY → Avatar.RespawnDeathMode.aimingMode (Runtime property descriptor)
- Avatar.RespawnDeathMode — DECLARES_PROPERTY → Avatar.RespawnDeathMode.camera (Runtime property descriptor)
- Avatar.RespawnDeathMode — DECLARES_PROPERTY → Avatar.RespawnDeathMode.curVehicleID (Runtime property descriptor)
- Avatar.RespawnDeathMode — DECLARES_PROPERTY → Avatar.RespawnDeathMode.isEnabled (Runtime property descriptor)
- Avatar.RespawnDeathMode — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- Avatar.ShotParams — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- Avatar.TIMER_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.TRIGGER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.TeamHealthbarMechanic — DECLARES_METHOD → Avatar.TeamHealthbarMechanic.getHealthPercentage (Runtime class dictionary)
- Avatar.TeamHealthbarMechanic — DECLARES_METHOD → Avatar.TeamHealthbarMechanic.handleKey (Runtime class dictionary)
- Avatar.TeamHealthbarMechanic — DECLARES_METHOD → Avatar.TeamHealthbarMechanic.onBecomeNonPlayer (Runtime class dictionary)
- Avatar.TeamHealthbarMechanic — DECLARES_METHOD → Avatar.TeamHealthbarMechanic.onBecomePlayer (Runtime class dictionary)
- Avatar.TeamHealthbarMechanic — DECLARES_METHOD → Avatar.TeamHealthbarMechanic.updateTeamsHealthPercentage (Runtime class dictionary)
- Avatar.TeamHealthbarMechanic — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.TriggersController — DECLARES_METHOD → Avatar.TriggersController.externalTrigger (Runtime class dictionary)
- Avatar.TriggersController — DECLARES_METHOD → Avatar.TriggersController.handleKey (Runtime class dictionary)
- Avatar.TriggersController — DECLARES_METHOD → Avatar.TriggersController.onBecomeNonPlayer (Runtime class dictionary)
- Avatar.TriggersController — DECLARES_METHOD → Avatar.TriggersController.onBecomePlayer (Runtime class dictionary)
- Avatar.TriggersController — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.VEHICLE_HIT_FLAGS — INHERITS → constants.BIN_FLAGS (Runtime class __bases__)
- Avatar.VEHICLE_SIEGE_STATE — DECLARES_METHOD → Avatar.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- Avatar.VEHICLE_SIEGE_STATE — DECLARES_METHOD → Avatar.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- Avatar.VEHICLE_SIEGE_STATE — DECLARES_METHOD → Avatar.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- Avatar.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.VehicleDeinitFailureException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- Avatar.VehicleHealthBroadcastListenerComponent — DECLARES_METHOD → Avatar.VehicleHealthBroadcastListenerComponent.handleKey (Runtime class dictionary)
- Avatar.VehicleHealthBroadcastListenerComponent — DECLARES_METHOD → Avatar.VehicleHealthBroadcastListenerComponent.onBecomeNonPlayer (Runtime class dictionary)
- Avatar.VehicleHealthBroadcastListenerComponent — DECLARES_METHOD → Avatar.VehicleHealthBroadcastListenerComponent.onBecomePlayer (Runtime class dictionary)
- Avatar.VehicleHealthBroadcastListenerComponent — DECLARES_METHOD → Avatar.VehicleHealthBroadcastListenerComponent.onEnterWorld (Runtime class dictionary)
- Avatar.VehicleHealthBroadcastListenerComponent — DECLARES_METHOD → Avatar.VehicleHealthBroadcastListenerComponent.onLeaveWorld (Runtime class dictionary)
- Avatar.VehicleHealthBroadcastListenerComponent — DECLARES_METHOD → Avatar.VehicleHealthBroadcastListenerComponent.onVehicleHealthChanged (Runtime class dictionary)
- Avatar.VehicleHealthBroadcastListenerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.VehicleRemovalController — DECLARES_METHOD → Avatar.VehicleRemovalController.handleKey (Runtime class dictionary)
- Avatar.VehicleRemovalController — DECLARES_METHOD → Avatar.VehicleRemovalController.onBecomeNonPlayer (Runtime class dictionary)
- Avatar.VehicleRemovalController — DECLARES_METHOD → Avatar.VehicleRemovalController.onBecomePlayer (Runtime class dictionary)
- Avatar.VehicleRemovalController — DECLARES_METHOD → Avatar.VehicleRemovalController.removeVehicle (Runtime class dictionary)
- Avatar.VehicleRemovalController — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.VehiclesSpawnListStorage — DECLARES_METHOD → Avatar.VehiclesSpawnListStorage.handleKey (Runtime class dictionary)
- Avatar.VehiclesSpawnListStorage — DECLARES_METHOD → Avatar.VehiclesSpawnListStorage.onBecomeNonPlayer (Runtime class dictionary)
- Avatar.VehiclesSpawnListStorage — DECLARES_METHOD → Avatar.VehiclesSpawnListStorage.onBecomePlayer (Runtime class dictionary)
- Avatar.VehiclesSpawnListStorage — DECLARES_METHOD → Avatar.VehiclesSpawnListStorage.updateSpawnList (Runtime class dictionary)
- Avatar.VehiclesSpawnListStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.VideoCameraControlMode — DECLARES_METHOD → Avatar.VideoCameraControlMode._createCamera (Runtime class dictionary)
- Avatar.VideoCameraControlMode — DECLARES_METHOD → Avatar.VideoCameraControlMode.enable (Runtime class dictionary)
- Avatar.VideoCameraControlMode — DECLARES_METHOD → Avatar.VideoCameraControlMode.getDesiredShotPoint (Runtime class dictionary)
- Avatar.VideoCameraControlMode — DECLARES_METHOD → Avatar.VideoCameraControlMode.handleKeyEvent (Runtime class dictionary)
- Avatar.VideoCameraControlMode — DECLARES_METHOD → Avatar.VideoCameraControlMode.handleMouseEvent (Runtime class dictionary)
- Avatar.VideoCameraControlMode — DECLARES_METHOD → Avatar.VideoCameraControlMode.isSelfVehicle (Runtime class dictionary)
- Avatar.VideoCameraControlMode — DECLARES_METHOD → Avatar.VideoCameraControlMode.onPostmortemActivation (Runtime class dictionary)
- Avatar.VideoCameraControlMode — DECLARES_METHOD → Avatar.VideoCameraControlMode.setForcedGuiControlMode (Runtime class dictionary)
- Avatar.VideoCameraControlMode — DECLARES_METHOD → Avatar.VideoCameraControlMode.teleport (Runtime class dictionary)
- Avatar.VideoCameraControlMode — DECLARES_METHOD → Avatar.VideoCameraControlMode.teleportByName (Runtime class dictionary)
- Avatar.VideoCameraControlMode — INHERITS → AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- Avatar.VisualScriptController — DECLARES_METHOD → Avatar.VisualScriptController.handleKey (Runtime class dictionary)
- Avatar.VisualScriptController — DECLARES_METHOD → Avatar.VisualScriptController.handleScriptEventFromServer (Runtime class dictionary)
- Avatar.VisualScriptController — DECLARES_METHOD → Avatar.VisualScriptController.onBecomeNonPlayer (Runtime class dictionary)
- Avatar.VisualScriptController — DECLARES_METHOD → Avatar.VisualScriptController.onBecomePlayer (Runtime class dictionary)
- Avatar.VisualScriptController — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar._CAPS — DECLARES_METHOD → Avatar._CAPS.check (Runtime class dictionary)
- Avatar._CAPS — DECLARES_METHOD → Avatar._CAPS.checkAll (Runtime class dictionary)
- Avatar._CAPS — DECLARES_METHOD → Avatar._CAPS.checkAny (Runtime class dictionary)
- Avatar._CAPS — DECLARES_METHOD → Avatar._CAPS.get (Runtime class dictionary)
- Avatar._CAPS — DECLARES_METHOD → Avatar._CAPS.init (Runtime class dictionary)
- Avatar._CRUISE_CONTROL_MODE — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar._INIT_STEPS — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- Avatar.proto_getter — DECLARES_METHOD → Avatar.proto_getter.get (Runtime class dictionary)
- Avatar.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- Avatar — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- Avatar — EXPOSES_RUNTIME_INSTANCE → ChatManager.ChatManager (Instance found in module global namespace)
- Avatar — EXPOSES_RUNTIME_INSTANCE → OfflineMapCreator.OfflineMapCreator (Instance found in module global namespace)
- Avatar — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- Avatar — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- Avatar — IMPORTS → Account (Runtime module namespace reference)
- Avatar — IMPORTS → AccountCommands (Runtime module namespace reference)
- Avatar — IMPORTS → AreaDestructibles (Runtime module namespace reference)
- Avatar — IMPORTS → AvatarInputHandler (Runtime module namespace reference)
- Avatar — IMPORTS → AvatarInputHandler.cameras (Runtime module namespace reference)
- Avatar — IMPORTS → AvatarInputHandler.keys_handlers (Runtime module namespace reference)
- Avatar — IMPORTS → AvatarPositionControl (Runtime module namespace reference)
- Avatar — IMPORTS → BattleReplay (Runtime module namespace reference)
- Avatar — IMPORTS → BigWorld (Runtime module namespace reference)
- Avatar — IMPORTS → ClientArena (Runtime module namespace reference)
- Avatar — IMPORTS → CommandMapping (Runtime module namespace reference)
- Avatar — IMPORTS → Event (Runtime module namespace reference)
- Avatar — IMPORTS → FlockManager (Runtime module namespace reference)
- Avatar — IMPORTS → Keys (Runtime module namespace reference)
- Avatar — IMPORTS → Math (Runtime module namespace reference)
- Avatar — IMPORTS → MusicControllerWWISE (Runtime module namespace reference)
- Avatar — IMPORTS → ProjectileMover (Runtime module namespace reference)
- Avatar — IMPORTS → ResMgr (Runtime module namespace reference)
- Avatar — IMPORTS → SoundGroups (Runtime module namespace reference)
- Avatar — IMPORTS → TriggersManager (Runtime module namespace reference)
- Avatar — IMPORTS → VOIP (Runtime module namespace reference)
- Avatar — IMPORTS → Vehicle (Runtime module namespace reference)
- Avatar — IMPORTS → VehicleGunRotator (Runtime module namespace reference)
- Avatar — IMPORTS → VehicleObserverGunRotator (Runtime module namespace reference)
- Avatar — IMPORTS → WWISE (Runtime module namespace reference)
- Avatar — IMPORTS → Weather (Runtime module namespace reference)
- Avatar — IMPORTS → WoT (Runtime module namespace reference)
- Avatar — IMPORTS → avatar_helpers.AvatarSyncData (Runtime module namespace reference)
- Avatar — IMPORTS → constants (Runtime module namespace reference)
- Avatar — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- Avatar — IMPORTS → gui.IngameSoundNotifications (Runtime module namespace reference)
- Avatar — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- Avatar — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)
- Avatar — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)
- Avatar — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- Avatar — IMPORTS → gui.prb_control.formatters.messages (Runtime module namespace reference)
- Avatar — IMPORTS → helpers.EffectsList (Runtime module namespace reference)
- Avatar — IMPORTS → helpers.bound_effects (Runtime module namespace reference)
- Avatar — IMPORTS → helpers.dependency (Runtime module namespace reference)
- Avatar — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- Avatar — IMPORTS → items.vehicles (Runtime module namespace reference)
- Avatar — IMPORTS → logging (Runtime module namespace reference)
- Avatar — IMPORTS → math (Runtime module namespace reference)
- Avatar — IMPORTS → messenger.MessengerEntry (Runtime module namespace reference)
- Avatar — IMPORTS → shared_utils.account_helpers.BattleResultsCache (Runtime module namespace reference)
- Avatar — IMPORTS → shared_utils.account_helpers.ClientInvitations (Runtime module namespace reference)
- Avatar — IMPORTS → shared_utils.avatar_helpers.DualGun (Runtime module namespace reference)
- Avatar — IMPORTS → typing (Runtime module namespace reference)
- Avatar — IMPORTS → weakref (Runtime module namespace reference)
- Avatar — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:56Z | runtime_introspection | Read-only REPL inventory: 1215 symbols and 1247 relationships.
- 2026-12-13T12:13:29Z | runtime_introspection | Read-only REPL inventory: 1215 symbols and 1247 relationships.
