# gui.mods.mod_mring_xray50m runtime API

- Module: gui.mods.mod_mring_xray50m
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:30Z
- Symbols: 293
- Resources: 0

## Runtime symbols

### gui.mods.mod_mring_xray50m

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BattleTankCircle", 
    "BigWorld", 
    "Math", 
    "PlayerAvatar", 
    "_mod_mring_xray50m_on_enter_world", 
    "_mod_mring_xray50m_on_leave_world", 
    "mod_mring_xray50m"
  ]
}

### gui.mods.mod_mring_xray50m.ARENA_PERIOD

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

### gui.mods.mod_mring_xray50m.BattleTankCircle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AREA_SIZE", 
    "CHECK_INTERVAL", 
    "COLOR_GREEN", 
    "HIDDEN_CAMERA_MODES", 
    "OVER_TERRAIN_HEIGHT", 
    "RADIUS", 
    "UPDATE_INTERVAL", 
    "VISUAL_PATH", 
    "_create_circle", 
    "_deactivate", 
    "_get_camera_mode", 
    "_get_player_vehicle", 
    "_is_vehicle_alive", 
    "_on_period_change", 
    "_read_flag", 
    "_schedule", 
    "_start_loop", 
    "_stop_loop", 
    "_tick", 
    "_update_visibility", 
    "attach", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.mods.mod_mring_xray50m.BattleTankCircle._create_circle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

### gui.mods.mod_mring_xray50m.BattleTankCircle._deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

### gui.mods.mod_mring_xray50m.BattleTankCircle._get_camera_mode

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

### gui.mods.mod_mring_xray50m.BattleTankCircle._get_player_vehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

### gui.mods.mod_mring_xray50m.BattleTankCircle._is_vehicle_alive

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

### gui.mods.mod_mring_xray50m.BattleTankCircle._on_period_change

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Start updates only during an active battle.

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

### gui.mods.mod_mring_xray50m.BattleTankCircle._read_flag

- Kind: method
- Signature: (self, obj, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

### gui.mods.mod_mring_xray50m.BattleTankCircle._schedule

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

### gui.mods.mod_mring_xray50m.BattleTankCircle._start_loop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

### gui.mods.mod_mring_xray50m.BattleTankCircle._stop_loop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

### gui.mods.mod_mring_xray50m.BattleTankCircle._tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

### gui.mods.mod_mring_xray50m.BattleTankCircle._update_visibility

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

### gui.mods.mod_mring_xray50m.BattleTankCircle.attach

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attach the mod to the player and arena.

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

### gui.mods.mod_mring_xray50m.BattleTankCircle.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Unsubscribe from arena events and stop the mod.

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar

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

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__clearTimedOutShooting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction

- Kind: method
- Signature: (self, vehicleID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait

- Kind: method
- Signature: (self, vehicleID, callback, waitCallsLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__destroyGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__doCmd

- Kind: method
- Signature: (self, doCmdMethod, cmd, callback, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode

- Kind: method
- Signature: (self, value, enableAiming)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__dumpVehicleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getLeftTime

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks

- Kind: method
- Signature: (self, deviceName, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus

- Kind: method
- Signature: (self, entity, isFocused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__gunDamagedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__initGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__initGunRotator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__makeScreenShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onArenaPeriodChange

- Kind: method
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onInitStepCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated

- Kind: method
- Signature: (self, vehicleID, newState, timeToNextState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onTimedOutCharge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__processVehicleAmmo

- Kind: method
- Signature: (self, vehicleID, compactDescr, quantity, quantityInClip, _, __, ___)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__processVehicleEquipments

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__reloadGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__reportClientStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__reportLag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__setIsOnArena

- Kind: method
- Signature: (self, onArena)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__showTimedOutShooting

- Kind: method
- Signature: (self, shotParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__startGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__startWaitingForCharge

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__startWaitingForShot

- Kind: method
- Signature: (self, shotParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__tryChargeCallback

- Kind: method
- Signature: (self, chargeActionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__tryShootCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__updateVehicleSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__updateVehicleStatus

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__verifyShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual

- Kind: method
- Signature: (self, vehicle, resetControllers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt

- Kind: method
- Signature: (self, cmd, int1, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt2

- Kind: method
- Signature: (self, cmd, int1, int2, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt2Str

- Kind: method
- Signature: (self, cmd, int1, int2, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt3

- Kind: method
- Signature: (self, cmd, int1, int2, int3, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt3Str

- Kind: method
- Signature: (self, cmd, int1, int2, int3, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt4

- Kind: method
- Signature: (self, cmd, int1, int2, int3, int4, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdIntArr

- Kind: method
- Signature: (self, cmd, arr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdIntArrStrArr

- Kind: method
- Signature: (self, cmd, intArr, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdIntStr

- Kind: method
- Signature: (self, cmd, int1, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdNoArgs

- Kind: method
- Signature: (self, cmd, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdStr

- Kind: method
- Signature: (self, cmd, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdStrArr

- Kind: method
- Signature: (self, cmd, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._mautorepair_original_on_enter_world

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._mautorepair_original_on_leave_world

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._mod_mring_xray50m_original_on_enter_world

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._mod_mring_xray50m_original_on_leave_world

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._mtvm_original_on_enter_world

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._mtvm_original_on_leave_world

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._vegcam_original_enter

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar._vegcam_original_leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.activateGoodie

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.addBotToArena

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.addBotToArenaEx

- Kind: method
- Signature: (self, vehicleTypeName, team, *moduleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.addOrRemoveMarkerTo

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.aimingInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.autoAim

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.autoAimVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.banUnbanUser

- Kind: method
- Signature: (self, accountDBID, restrType, banPeriod, reason, isBan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.battleEventsSummary

- Kind: method
- Signature: (self, summary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.beforeSetupUpdate

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.canMakeDualShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.cancelChargeCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.cancelShootingCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.cancelWaitingForShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.change_rank_xp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.consistentMatrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.controlAnotherVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.deviceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.dropStopUntilFireMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.enableOwnVehicleAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.enableServerAim

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.enemySPGHit

- Kind: method
- Signature: (self, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.enemySPGShotSound

- Kind: method
- Signature: (self, shooterPosition, targetPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.explodeProjectile

- Kind: method
- Signature: (self, shotID, effectsIndex, prefabEffIndex, effectMaterialIndex, shellTypeIdx, shellCaliber, endPoint, velocityDir, speed, damagedDestructibles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.fireInVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.flGetAbilitiesProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.followTeamID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.getAttachedVehicleTurretMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.getForcedGuiControlModeFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleHullAimingPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehiclePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleShotDispersionAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleSpeeds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleStabilisedMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.getVehicleAttached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.getVehicleDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.handleVehicleCollidedVehicle

- Kind: method
- Signature: (self, vehA, vehB, hitPt, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.hasBonusCap

- Kind: method
- Signature: (self, bonusCap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.hotReloadCGF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.inCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.initCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.initSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.isDisableRespawnMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.isForcedGuiControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.isObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.isOnArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.isOwnBarrelUnderWater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.isPlayerInSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.isSimulationSceneActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.isSynchronized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.isVehicleAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.isVehicleDrowning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.isVehicleMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.isVehicleOverturned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.isVehiclesColorized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.isWaitingForShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.killEngine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.leaveArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.loadPrerequisites

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.logBattleLoadingFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.logXMPPEvents

- Kind: method
- Signature: (self, intArr, strArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.magneticAutoAimTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.makeDefaultAvatarShotParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.makeDenunciation

- Kind: method
- Signature: (self, violatorID, topicID, violatorKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.makeVehicleMovementCommandByKeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.messenger_onActionByServer_chat2

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.modifyPlayerRelations

- Kind: method
- Signature: (self, targetVehicleID, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.moveVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.moveVehicleByCurrentKeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.muteSounds

- Kind: method
- Signature: (self, newMuteSounds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onAutoAimVehicleLost

- Kind: method
- Signature: (self, lossReasonFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onBattleEvents

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onCmdResponse

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onCmdResponseExt

- Kind: method
- Signature: (self, requestID, resultID, errorStr, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onCollisionWithVehicle

- Kind: method
- Signature: (self, point, energy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onFrictionWithVehicle

- Kind: method
- Signature: (self, otherID, frictionPoint, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onIGRTypeChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onKickedFromArena

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onLockTarget

- Kind: method
- Signature: (self, state, playVoiceNotifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onLoginToCellFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onObservedByEnemy

- Kind: method
- Signature: (self, vehicleID, detectionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onPrereqsLoaded

- Kind: method
- Signature: (self, resNames, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onRandomEvent

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onRankUpdated

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onRepairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onRoundFinished

- Kind: method
- Signature: (self, winnerTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onSightPointerEnemySpotted

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onSightPointerInSectorChanged

- Kind: method
- Signature: (self, isScanning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onSightPointerVehicleDetected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onSpaceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onStreamComplete

- Kind: method
- Signature: (self, streamID, desc, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onUnitCallOk

- Kind: method
- Signature: (self, requestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onUnitError

- Kind: method
- Signature: (self, requestID, curUnitMgrID, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.physicModeChanged

- Kind: method
- Signature: (self, newMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.playSoundIfNotMuted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.predictVehicleSetting

- Kind: method
- Signature: (self, vehicleID, code, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.processInvitations

- Kind: method
- Signature: (self, invitations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.projectileMover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.receiveAccountStats

- Kind: method
- Signature: (self, requestID, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.receiveBattleResults

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.receiveEmptyBattleResults

- Kind: method
- Signature: (self, _isSuccess, _data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.receiveNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.receivePhysicsDebugInfo

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.redrawVehicleOnRespawn

- Kind: method
- Signature: (self, vehicleID, newVehCompactDescr, newVehOutfitCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.reloadPlans

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.replenishAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.requestAccountStats

- Kind: method
- Signature: (self, names, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.requestToken

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.resetVehicleAmmo

- Kind: method
- Signature: (self, oldCompactDescr, newCompactDescr, quantity, stage, timeRemaining, totalTime, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.selectPlayer

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.setClientReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.setComponentsVisibility

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.setForcedGuiControlMode

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.setIsObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.setPlayerReadyToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.setProjectilesPause

- Kind: method
- Signature: (self, isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.setUpdatedGoodiesSnapshot

- Kind: method
- Signature: (self, updatedSnapshot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.setVehicleOverturned

- Kind: method
- Signature: (self, isOverturned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.set_isGunLocked

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.set_observableTeamID

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.set_ownVehicleAuxPhysicsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.set_ownVehicleGear

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.set_ownVehicleHullAimingPitchPacked

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.set_playerVehicleID

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.shoot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.shootDualGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.showDevelopmentInfo

- Kind: method
- Signature: (self, code, arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.showOtherVehicleDamagedDevices

- Kind: method
- Signature: (self, vehicleID, damagedExtras, destroyedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.showOwnVehicleHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, crits, isBlocked, isShellHE, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.showShotResults

- Kind: method
- Signature: (self, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.showTracer

- Kind: method
- Signature: (self, shooterID, shotID, isRicochet, effectsIndex, prefabEffIndex, shellTypeIdx, shellCaliber, refStartPoint, velocity, gravity, maxShotDist, gunIndex, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.showVehicleDamageInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.showVehicleError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.startResurrecting

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.startWaitingForShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.stopSetupSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.stopTracer

- Kind: method
- Signature: (self, shotID, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.storeClientCtx

- Kind: method
- Signature: (self, clientCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.syncVehicleAttrs

- Kind: method
- Signature: (self, vehicleID, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.targetBlur

- Kind: method
- Signature: (self, prevEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.targetFocus

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.teleportVehicle

- Kind: method
- Signature: (self, position, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.tuneupVehicle

- Kind: method
- Signature: (self, jsonStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.tuneupVehiclePhysics

- Kind: method
- Signature: (self, jsonStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.update

- Kind: method
- Signature: (self, pickledDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateArena

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateBurnoutUnavailable

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateBurnoutWarning

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateCarriedFlagPositions

- Kind: method
- Signature: (self, flagIDs, positions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateDeathZoneWarningNotification

- Kind: method
- Signature: (self, enable, playerEntering, strikeTime, waveDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateDestroyedDevicesIsRepairing

- Kind: method
- Signature: (self, vehicleID, extraIndex, progress, timeLeft, repairMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateDrownLevel

- Kind: method
- Signature: (self, vehicleID, level, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateDualGunState

- Kind: method
- Signature: (self, vehicleID, activeGun, gunStates, cooldownTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateDualGunStatus

- Kind: method
- Signature: (self, vehicleID, status, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateGunMarker

- Kind: method
- Signature: (self, vehicleID, shotPos, shotVec, dispersionAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateMultiGunCollisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateOverturnLevel

- Kind: method
- Signature: (self, vehicleID, level, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updatePersonalDeathZoneWarningNotification

- Kind: method
- Signature: (self, visible, strikeDelay, launchTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateQuestProgress

- Kind: method
- Signature: (self, questID, progressesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateResourceAmount

- Kind: method
- Signature: (self, resourcePointID, newAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateSiegeStateStatus

- Kind: method
- Signature: (self, vehicleID, status, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateTargetVehicleID

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateTargetingInfo

- Kind: method
- Signature: (self, entityId, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed, shotDispMultiplierFactor, gunShotDispersionFactorsTurretRotation, chassisShotDispersionFactorsMovement, chassisShotDispersionFactorsRotation, gunShotDispersionFactorsAfterShot, aimingTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleAmmo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleAmmoStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleClipReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleDeathZoneTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleDestroyTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleGunReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, health, deathReasonID, isCrewActive, isRespawn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleOptionalDeviceStatus

- Kind: method
- Signature: (self, vehicleID, deviceID, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, vehicleID, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleSetting

- Kind: method
- Signature: (self, vehicleID, code, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleSettings

- Kind: method
- Signature: (self, vehicleSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.userSeesWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.vehicle_onAppearanceReady

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.vehicle_onLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.verifyShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m.PlayerAvatar.waitForPlayerChoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_mring_xray50m.PlayerAvatar"
}

### gui.mods.mod_mring_xray50m._mod_mring_xray50m_on_enter_world

- Kind: function
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_mring_xray50m._mod_mring_xray50m_on_leave_world

- Kind: function
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_mring_xray50m.mod_mring_xray50m

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "_model", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_area", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_running", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_callback_id", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_arena", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_motor", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_player_vehicle", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_visible", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_player", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.mods.mod_mring_xray50m.BattleTankCircle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.mods.mod_mring_xray50m.BattleTankCircle — DECLARES_METHOD → gui.mods.mod_mring_xray50m.BattleTankCircle._create_circle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle — DECLARES_METHOD → gui.mods.mod_mring_xray50m.BattleTankCircle._deactivate (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle — DECLARES_METHOD → gui.mods.mod_mring_xray50m.BattleTankCircle._get_camera_mode (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle — DECLARES_METHOD → gui.mods.mod_mring_xray50m.BattleTankCircle._get_player_vehicle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle — DECLARES_METHOD → gui.mods.mod_mring_xray50m.BattleTankCircle._is_vehicle_alive (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle — DECLARES_METHOD → gui.mods.mod_mring_xray50m.BattleTankCircle._on_period_change (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle — DECLARES_METHOD → gui.mods.mod_mring_xray50m.BattleTankCircle._read_flag (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle — DECLARES_METHOD → gui.mods.mod_mring_xray50m.BattleTankCircle._schedule (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle — DECLARES_METHOD → gui.mods.mod_mring_xray50m.BattleTankCircle._start_loop (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle — DECLARES_METHOD → gui.mods.mod_mring_xray50m.BattleTankCircle._stop_loop (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle — DECLARES_METHOD → gui.mods.mod_mring_xray50m.BattleTankCircle._tick (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle — DECLARES_METHOD → gui.mods.mod_mring_xray50m.BattleTankCircle._update_visibility (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle — DECLARES_METHOD → gui.mods.mod_mring_xray50m.BattleTankCircle.attach (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle — DECLARES_METHOD → gui.mods.mod_mring_xray50m.BattleTankCircle.stop (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.BattleTankCircle — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__clearTimedOutShooting (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__destroyGUI (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__doCmd (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__dumpVehicleState (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getLeftTime (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getRequestID (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__gunDamagedSound (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__initGUI (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__initGunRotator (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__makeScreenShot (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onAction (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onArenaPeriodChange (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onInitStepCompleted (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onTimedOutCharge (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__processVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__processVehicleEquipments (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__reloadGUI (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__reportClientStats (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__reportLag (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__setIsOnArena (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__showTimedOutShooting (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__startGUI (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__startVehicleVisual (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__startWaitingForCharge (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__startWaitingForShot (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__tryChargeCallback (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__tryShootCallback (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__updateVehicleSetting (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__updateVehicleStatus (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__verifyShooting (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt2 (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt2Str (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt3 (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt3Str (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdInt4 (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdIntArr (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdIntArrStrArr (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdIntStr (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdNoArgs (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdStr (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._doCmdStrArr (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._mautorepair_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._mautorepair_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._mod_mring_xray50m_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._mod_mring_xray50m_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._mtvm_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._mtvm_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._update (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._vegcam_original_enter (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar._vegcam_original_leave (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.activateGoodie (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.addBotToArena (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.addBotToArenaEx (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.addOrRemoveMarkerTo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.autoAim (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.banUnbanUser (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.battleEventsSummary (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.beforeSetupUpdate (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.cancelChargeCB (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.cancelShootingCB (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.cancelWaitingForShot (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.change_rank_xp (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.controlAnotherVehicle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.dropStopUntilFireMode (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.enableOwnVehicleAutorotation (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.enableServerAim (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.enemySPGHit (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.enemySPGShotSound (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.explodeProjectile (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.flGetAbilitiesProperties (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.getAttachedVehicleTurretMatrix (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.getForcedGuiControlModeFlags (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleHullAimingPitch (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleMatrix (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehiclePosition (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleShotDispersionAngle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleSpeeds (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.getOwnVehicleStabilisedMatrix (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.getVehicleAttached (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.getVehicleDescriptor (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.handleKey (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.handleKeyEvent (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.handleVehicleCollidedVehicle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.hasBonusCap (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.hotReloadCGF (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.initSpace (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.isForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.isObserver (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.isPlayerInSquad (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.isSynchronized (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.isVehicleMoving (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.isVehiclesColorized (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.killEngine (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.leaveArena (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.loadPrerequisites (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.logBattleLoadingFinished (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.logXMPPEvents (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.makeDefaultAvatarShotParams (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.makeDenunciation (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.makeVehicleMovementCommandByKeys (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.messenger_onActionByServer_chat2 (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.modifyPlayerRelations (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.moveVehicle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.moveVehicleByCurrentKeys (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.muteSounds (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onAutoAimVehicleLost (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onBattleEvents (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onBecomeNonPlayer (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onBecomePlayer (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onCmdResponse (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onCmdResponseExt (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onCollisionWithVehicle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onDynamicComponentCreated (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onEnterWorld (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onFrictionWithVehicle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onIGRTypeChanged (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onKickedFromArena (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onKickedFromServer (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onLeaveWorld (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onLockTarget (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onLoginToCellFailed (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onObservedByEnemy (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onPrereqsLoaded (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onRandomEvent (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onRankUpdated (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onRepairPointAction (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onRoundFinished (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onSightPointerEnemySpotted (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onSightPointerInSectorChanged (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onSightPointerVehicleDetected (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onSpaceLoaded (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onStreamComplete (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onSwitchViewpoint (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onTokenReceived (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onUnitCallOk (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onUnitError (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.onVehicleChanged (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.physicModeChanged (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.playSoundIfNotMuted (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.predictVehicleSetting (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.prerequisites (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.processInvitations (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.projectileMover (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.receiveAccountStats (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.receiveBattleResults (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.receiveEmptyBattleResults (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.receiveNotification (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.receivePhysicsDebugInfo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.redrawVehicleOnRespawn (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.reload (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.reloadPlans (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.replenishAmmo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.requestAccountStats (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.requestToken (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.resetVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.selectPlayer (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.setClientReady (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.setComponentsVisibility (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.setForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.setIsObserver (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.setPlayerReadyToBattle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.setProjectilesPause (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.setUpdatedGoodiesSnapshot (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.setVehicleOverturned (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.set_isGunLocked (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.set_observableTeamID (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.set_ownVehicleAuxPhysicsData (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.set_ownVehicleGear (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.set_ownVehicleHullAimingPitchPacked (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.set_playerVehicleID (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.shoot (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.shootDualGun (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.showDevelopmentInfo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.showOtherVehicleDamagedDevices (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.showOwnVehicleHitDirection (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.showShotResults (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.showTracer (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.showVehicleDamageInfo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.showVehicleError (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.startResurrecting (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.startWaitingForShot (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.stopSetupSelection (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.stopTracer (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.storeClientCtx (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.syncVehicleAttrs (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.targetBlur (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.targetFocus (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.teleportVehicle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.tuneupVehicle (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.tuneupVehiclePhysics (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.update (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateArena (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateAvatarPrivateStats (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateBurnoutUnavailable (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateBurnoutWarning (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateCarriedFlagPositions (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateDeathZoneWarningNotification (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateDestroyedDevicesIsRepairing (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateDrownLevel (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateDualGunState (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateDualGunStatus (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateGunMarker (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateMultiGunCollisions (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateOverturnLevel (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updatePersonalDeathZoneWarningNotification (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateQuestProgress (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateResourceAmount (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateSiegeStateStatus (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateTargetVehicleID (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateTargetingInfo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleAmmoStates (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleClipReloadTime (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleDeathZoneTimer (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleDestroyTimer (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleGunReloadTime (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleHealth (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleOptionalDeviceStatus (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleSetting (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.updateVehicleSettings (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.userSeesWorld (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.vehicle_onAppearanceReady (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.vehicle_onLeaveWorld (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.verifyShooting (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_mring_xray50m.PlayerAvatar.waitForPlayerChoice (Runtime class dictionary)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.aimingInfo (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.autoAimVehicle (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.canMakeDualShot (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.consistentMatrices (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.deviceStates (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.fireInVehicle (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.followTeamID (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.inCharge (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.initCompleted (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.isDisableRespawnMode (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.isOnArena (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.isOwnBarrelUnderWater (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.isSimulationSceneActive (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.isVehicleAlive (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.isVehicleDrowning (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.isVehicleOverturned (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.isWaitingForShot (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.magneticAutoAimTags (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.target (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_mring_xray50m.PlayerAvatar.vehicles (Runtime property descriptor)
- gui.mods.mod_mring_xray50m.PlayerAvatar — INHERITS → BigWorld.Entity (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar — INHERITS → ClientChat.ClientChat (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar — INHERITS → avatar_components.AvatarObserver.AvatarObserver (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar — INHERITS → avatar_components.CombatEquipmentManager.CombatEquipmentManager (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar — INHERITS → avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar — INHERITS → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar — INHERITS → avatar_components.avatar_epic_data.AvatarEpicData (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar — INHERITS → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar — INHERITS → avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar — INHERITS → avatar_components.team_healthbar_mechanic.TeamHealthbarMechanic (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar — INHERITS → avatar_components.triggers_controller.TriggersController (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar — INHERITS → avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar — INHERITS → avatar_components.vehicle_removal_controller.VehicleRemovalController (Runtime class __bases__)
- gui.mods.mod_mring_xray50m.PlayerAvatar — INHERITS → avatar_components.visual_script_controller.VisualScriptController (Runtime class __bases__)
- gui.mods.mod_mring_xray50m — EXPOSES_RUNTIME_INSTANCE → gui.mods.mod_mring_xray50m.BattleTankCircle (Instance found in module global namespace)
- gui.mods.mod_mring_xray50m — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.mods.mod_mring_xray50m — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:30Z | runtime_introspection | Read-only REPL inventory: 293 symbols and 304 relationships.
