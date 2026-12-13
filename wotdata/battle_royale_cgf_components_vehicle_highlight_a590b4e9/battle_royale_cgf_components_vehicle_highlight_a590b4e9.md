# battle_royale.cgf_components.vehicle_highlight runtime API

- Module: battle_royale.cgf_components.vehicle_highlight
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:35Z
- Symbols: 280
- Resources: 0

## Runtime symbols

### battle_royale.cgf_components.vehicle_highlight

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CTRL_MODES", 
    "CTRL_MODE_NAME", 
    "GenericComponents", 
    "IS_CLIENT", 
    "PlayerAvatar", 
    "VehicleHighlightSystem", 
    "absolute_import"
  ]
}

### battle_royale.cgf_components.vehicle_highlight.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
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

### battle_royale.cgf_components.vehicle_highlight.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar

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

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__clearTimedOutShooting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction

- Kind: method
- Signature: (self, vehicleID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait

- Kind: method
- Signature: (self, vehicleID, callback, waitCallsLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__destroyGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__doCmd

- Kind: method
- Signature: (self, doCmdMethod, cmd, callback, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode

- Kind: method
- Signature: (self, value, enableAiming)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__dumpVehicleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getLeftTime

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks

- Kind: method
- Signature: (self, deviceName, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus

- Kind: method
- Signature: (self, entity, isFocused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__gunDamagedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__initGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__initGunRotator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__makeScreenShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onArenaPeriodChange

- Kind: method
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onInitStepCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated

- Kind: method
- Signature: (self, vehicleID, newState, timeToNextState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onTimedOutCharge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__processVehicleAmmo

- Kind: method
- Signature: (self, vehicleID, compactDescr, quantity, quantityInClip, _, __, ___)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__processVehicleEquipments

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__reloadGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__reportClientStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__reportLag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__setIsOnArena

- Kind: method
- Signature: (self, onArena)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__showTimedOutShooting

- Kind: method
- Signature: (self, shotParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__startGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__startWaitingForCharge

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__startWaitingForShot

- Kind: method
- Signature: (self, shotParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__tryChargeCallback

- Kind: method
- Signature: (self, chargeActionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__tryShootCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__updateVehicleSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__updateVehicleStatus

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__verifyShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual

- Kind: method
- Signature: (self, vehicle, resetControllers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt

- Kind: method
- Signature: (self, cmd, int1, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt2

- Kind: method
- Signature: (self, cmd, int1, int2, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt2Str

- Kind: method
- Signature: (self, cmd, int1, int2, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt3

- Kind: method
- Signature: (self, cmd, int1, int2, int3, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt3Str

- Kind: method
- Signature: (self, cmd, int1, int2, int3, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt4

- Kind: method
- Signature: (self, cmd, int1, int2, int3, int4, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdIntArr

- Kind: method
- Signature: (self, cmd, arr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdIntArrStrArr

- Kind: method
- Signature: (self, cmd, intArr, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdIntStr

- Kind: method
- Signature: (self, cmd, int1, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdNoArgs

- Kind: method
- Signature: (self, cmd, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdStr

- Kind: method
- Signature: (self, cmd, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdStrArr

- Kind: method
- Signature: (self, cmd, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mautorepair_original_on_enter_world

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mautorepair_original_on_leave_world

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mod_mring_xray50m_original_on_enter_world

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mod_mring_xray50m_original_on_leave_world

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mtvm_original_on_enter_world

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mtvm_original_on_leave_world

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._vegcam_original_enter

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._vegcam_original_leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.activateGoodie

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.addBotToArena

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.addBotToArenaEx

- Kind: method
- Signature: (self, vehicleTypeName, team, *moduleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.addOrRemoveMarkerTo

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.aimingInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.autoAim

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.autoAimVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.banUnbanUser

- Kind: method
- Signature: (self, accountDBID, restrType, banPeriod, reason, isBan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.battleEventsSummary

- Kind: method
- Signature: (self, summary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.beforeSetupUpdate

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.canMakeDualShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.cancelChargeCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.cancelShootingCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.cancelWaitingForShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.change_rank_xp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.consistentMatrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.controlAnotherVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.deviceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.dropStopUntilFireMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.enableOwnVehicleAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.enableServerAim

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.enemySPGHit

- Kind: method
- Signature: (self, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.enemySPGShotSound

- Kind: method
- Signature: (self, shooterPosition, targetPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.explodeProjectile

- Kind: method
- Signature: (self, shotID, effectsIndex, prefabEffIndex, effectMaterialIndex, shellTypeIdx, shellCaliber, endPoint, velocityDir, speed, damagedDestructibles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.fireInVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.flGetAbilitiesProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.followTeamID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getAttachedVehicleTurretMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getForcedGuiControlModeFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleHullAimingPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehiclePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleShotDispersionAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleSpeeds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleStabilisedMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getVehicleAttached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getVehicleDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.handleVehicleCollidedVehicle

- Kind: method
- Signature: (self, vehA, vehB, hitPt, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.hasBonusCap

- Kind: method
- Signature: (self, bonusCap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.hotReloadCGF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.inCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.initCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.initSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isDisableRespawnMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isForcedGuiControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isOnArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isOwnBarrelUnderWater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isPlayerInSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isSimulationSceneActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isSynchronized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehicleAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehicleDrowning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehicleMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehicleOverturned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehiclesColorized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isWaitingForShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.killEngine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.leaveArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.loadPrerequisites

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.logBattleLoadingFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.logXMPPEvents

- Kind: method
- Signature: (self, intArr, strArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.magneticAutoAimTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.makeDefaultAvatarShotParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.makeDenunciation

- Kind: method
- Signature: (self, violatorID, topicID, violatorKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.makeVehicleMovementCommandByKeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.messenger_onActionByServer_chat2

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.modifyPlayerRelations

- Kind: method
- Signature: (self, targetVehicleID, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.moveVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.moveVehicleByCurrentKeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.muteSounds

- Kind: method
- Signature: (self, newMuteSounds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onAutoAimVehicleLost

- Kind: method
- Signature: (self, lossReasonFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onBattleEvents

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onCmdResponse

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onCmdResponseExt

- Kind: method
- Signature: (self, requestID, resultID, errorStr, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onCollisionWithVehicle

- Kind: method
- Signature: (self, point, energy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onFrictionWithVehicle

- Kind: method
- Signature: (self, otherID, frictionPoint, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onIGRTypeChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onKickedFromArena

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onLockTarget

- Kind: method
- Signature: (self, state, playVoiceNotifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onLoginToCellFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onObservedByEnemy

- Kind: method
- Signature: (self, vehicleID, detectionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onPrereqsLoaded

- Kind: method
- Signature: (self, resNames, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onRandomEvent

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onRankUpdated

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onRepairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onRoundFinished

- Kind: method
- Signature: (self, winnerTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSightPointerEnemySpotted

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSightPointerInSectorChanged

- Kind: method
- Signature: (self, isScanning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSightPointerVehicleDetected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSpaceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onStreamComplete

- Kind: method
- Signature: (self, streamID, desc, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onUnitCallOk

- Kind: method
- Signature: (self, requestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onUnitError

- Kind: method
- Signature: (self, requestID, curUnitMgrID, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.physicModeChanged

- Kind: method
- Signature: (self, newMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.playSoundIfNotMuted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.predictVehicleSetting

- Kind: method
- Signature: (self, vehicleID, code, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.processInvitations

- Kind: method
- Signature: (self, invitations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.projectileMover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receiveAccountStats

- Kind: method
- Signature: (self, requestID, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receiveBattleResults

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receiveEmptyBattleResults

- Kind: method
- Signature: (self, _isSuccess, _data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receiveNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receivePhysicsDebugInfo

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.redrawVehicleOnRespawn

- Kind: method
- Signature: (self, vehicleID, newVehCompactDescr, newVehOutfitCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.reloadPlans

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.replenishAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.requestAccountStats

- Kind: method
- Signature: (self, names, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.requestToken

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.resetVehicleAmmo

- Kind: method
- Signature: (self, oldCompactDescr, newCompactDescr, quantity, stage, timeRemaining, totalTime, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.selectPlayer

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setClientReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setComponentsVisibility

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setForcedGuiControlMode

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setIsObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setPlayerReadyToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setProjectilesPause

- Kind: method
- Signature: (self, isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setUpdatedGoodiesSnapshot

- Kind: method
- Signature: (self, updatedSnapshot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setVehicleOverturned

- Kind: method
- Signature: (self, isOverturned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_isGunLocked

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_observableTeamID

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_ownVehicleAuxPhysicsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_ownVehicleGear

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_ownVehicleHullAimingPitchPacked

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_playerVehicleID

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.shoot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.shootDualGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showDevelopmentInfo

- Kind: method
- Signature: (self, code, arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showOtherVehicleDamagedDevices

- Kind: method
- Signature: (self, vehicleID, damagedExtras, destroyedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showOwnVehicleHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, crits, isBlocked, isShellHE, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showShotResults

- Kind: method
- Signature: (self, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showTracer

- Kind: method
- Signature: (self, shooterID, shotID, isRicochet, effectsIndex, prefabEffIndex, shellTypeIdx, shellCaliber, refStartPoint, velocity, gravity, maxShotDist, gunIndex, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showVehicleDamageInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showVehicleError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.startResurrecting

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.startWaitingForShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.stopSetupSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.stopTracer

- Kind: method
- Signature: (self, shotID, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.storeClientCtx

- Kind: method
- Signature: (self, clientCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.syncVehicleAttrs

- Kind: method
- Signature: (self, vehicleID, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.targetBlur

- Kind: method
- Signature: (self, prevEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.targetFocus

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.teleportVehicle

- Kind: method
- Signature: (self, position, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.tuneupVehicle

- Kind: method
- Signature: (self, jsonStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.tuneupVehiclePhysics

- Kind: method
- Signature: (self, jsonStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.update

- Kind: method
- Signature: (self, pickledDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateArena

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateBurnoutUnavailable

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateBurnoutWarning

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateCarriedFlagPositions

- Kind: method
- Signature: (self, flagIDs, positions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDeathZoneWarningNotification

- Kind: method
- Signature: (self, enable, playerEntering, strikeTime, waveDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDestroyedDevicesIsRepairing

- Kind: method
- Signature: (self, vehicleID, extraIndex, progress, timeLeft, repairMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDrownLevel

- Kind: method
- Signature: (self, vehicleID, level, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDualGunState

- Kind: method
- Signature: (self, vehicleID, activeGun, gunStates, cooldownTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDualGunStatus

- Kind: method
- Signature: (self, vehicleID, status, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateGunMarker

- Kind: method
- Signature: (self, vehicleID, shotPos, shotVec, dispersionAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateMultiGunCollisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateOverturnLevel

- Kind: method
- Signature: (self, vehicleID, level, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updatePersonalDeathZoneWarningNotification

- Kind: method
- Signature: (self, visible, strikeDelay, launchTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateQuestProgress

- Kind: method
- Signature: (self, questID, progressesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateResourceAmount

- Kind: method
- Signature: (self, resourcePointID, newAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateSiegeStateStatus

- Kind: method
- Signature: (self, vehicleID, status, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateTargetVehicleID

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateTargetingInfo

- Kind: method
- Signature: (self, entityId, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed, shotDispMultiplierFactor, gunShotDispersionFactorsTurretRotation, chassisShotDispersionFactorsMovement, chassisShotDispersionFactorsRotation, gunShotDispersionFactorsAfterShot, aimingTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleAmmo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleAmmoStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleClipReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleDeathZoneTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleDestroyTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleGunReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, health, deathReasonID, isCrewActive, isRespawn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleOptionalDeviceStatus

- Kind: method
- Signature: (self, vehicleID, deviceID, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, vehicleID, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleSetting

- Kind: method
- Signature: (self, vehicleID, code, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleSettings

- Kind: method
- Signature: (self, vehicleSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.userSeesWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.vehicle_onAppearanceReady

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.vehicle_onLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.verifyShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.waitForPlayerChoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.PlayerAvatar"
}

### battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AvatarActivated", 
    "AvatarDeactivated", 
    "Reactions", 
    "onAdded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem.onAdded

- Kind: method
- Signature: (self, controlModeStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem"
}

### battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem.onRemoved

- Kind: method
- Signature: (self, controlModeStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem"
}

### battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.cgf_components.vehicle_highlight.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__clearTimedOutShooting (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__destroyGUI (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__doCmd (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__dumpVehicleState (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getLeftTime (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getRequestID (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__gunDamagedSound (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__initGUI (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__initGunRotator (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__makeScreenShot (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onAction (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onArenaPeriodChange (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onInitStepCompleted (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onTimedOutCharge (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__processVehicleAmmo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__processVehicleEquipments (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__reloadGUI (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__reportClientStats (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__reportLag (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__setIsOnArena (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__showTimedOutShooting (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__startGUI (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__startVehicleVisual (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__startWaitingForCharge (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__startWaitingForShot (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__tryChargeCallback (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__tryShootCallback (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__updateVehicleSetting (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__updateVehicleStatus (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__verifyShooting (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt2 (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt2Str (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt3 (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt3Str (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdInt4 (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdIntArr (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdIntArrStrArr (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdIntStr (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdNoArgs (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdStr (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._doCmdStrArr (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mautorepair_original_on_enter_world (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mautorepair_original_on_leave_world (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mod_mring_xray50m_original_on_enter_world (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mod_mring_xray50m_original_on_leave_world (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mtvm_original_on_enter_world (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._mtvm_original_on_leave_world (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._update (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._vegcam_original_enter (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar._vegcam_original_leave (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.activateGoodie (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.addBotToArena (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.addBotToArenaEx (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.addOrRemoveMarkerTo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.autoAim (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.banUnbanUser (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.battleEventsSummary (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.beforeSetupUpdate (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.cancelChargeCB (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.cancelShootingCB (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.cancelWaitingForShot (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.change_rank_xp (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.controlAnotherVehicle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.dropStopUntilFireMode (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.enableOwnVehicleAutorotation (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.enableServerAim (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.enemySPGHit (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.enemySPGShotSound (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.explodeProjectile (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.flGetAbilitiesProperties (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getAttachedVehicleTurretMatrix (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getForcedGuiControlModeFlags (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleHullAimingPitch (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleMatrix (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehiclePosition (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleShotDispersionAngle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleSpeeds (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getOwnVehicleStabilisedMatrix (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getVehicleAttached (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.getVehicleDescriptor (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.handleKey (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.handleKeyEvent (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.handleVehicleCollidedVehicle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.hasBonusCap (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.hotReloadCGF (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.initSpace (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isForcedGuiControlMode (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isObserver (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isPlayerInSquad (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isSynchronized (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehicleMoving (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehiclesColorized (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.killEngine (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.leaveArena (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.loadPrerequisites (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.logBattleLoadingFinished (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.logXMPPEvents (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.makeDefaultAvatarShotParams (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.makeDenunciation (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.makeVehicleMovementCommandByKeys (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.messenger_onActionByServer_chat2 (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.modifyPlayerRelations (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.moveVehicle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.moveVehicleByCurrentKeys (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.muteSounds (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onAutoAimVehicleLost (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onBattleEvents (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onBecomeNonPlayer (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onBecomePlayer (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onCmdResponse (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onCmdResponseExt (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onCollisionWithVehicle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onDynamicComponentCreated (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onEnterWorld (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onFrictionWithVehicle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onIGRTypeChanged (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onKickedFromArena (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onKickedFromServer (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onLeaveWorld (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onLockTarget (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onLoginToCellFailed (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onObservedByEnemy (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onPrereqsLoaded (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onRandomEvent (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onRankUpdated (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onRepairPointAction (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onRoundFinished (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSightPointerEnemySpotted (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSightPointerInSectorChanged (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSightPointerVehicleDetected (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSpaceLoaded (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onStreamComplete (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onSwitchViewpoint (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onTokenReceived (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onUnitCallOk (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onUnitError (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.onVehicleChanged (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.physicModeChanged (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.playSoundIfNotMuted (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.predictVehicleSetting (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.prerequisites (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.processInvitations (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.projectileMover (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receiveAccountStats (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receiveBattleResults (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receiveEmptyBattleResults (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receiveNotification (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.receivePhysicsDebugInfo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.redrawVehicleOnRespawn (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.reload (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.reloadPlans (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.replenishAmmo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.requestAccountStats (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.requestToken (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.resetVehicleAmmo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.selectPlayer (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setClientReady (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setComponentsVisibility (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setForcedGuiControlMode (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setIsObserver (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setPlayerReadyToBattle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setProjectilesPause (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setUpdatedGoodiesSnapshot (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.setVehicleOverturned (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_isGunLocked (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_observableTeamID (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_ownVehicleAuxPhysicsData (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_ownVehicleGear (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_ownVehicleHullAimingPitchPacked (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.set_playerVehicleID (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.shoot (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.shootDualGun (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showDevelopmentInfo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showOtherVehicleDamagedDevices (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showOwnVehicleHitDirection (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showShotResults (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showTracer (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showVehicleDamageInfo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.showVehicleError (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.startResurrecting (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.startWaitingForShot (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.stopSetupSelection (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.stopTracer (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.storeClientCtx (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.syncVehicleAttrs (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.targetBlur (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.targetFocus (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.teleportVehicle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.tuneupVehicle (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.tuneupVehiclePhysics (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.update (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateArena (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateBurnoutUnavailable (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateBurnoutWarning (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateCarriedFlagPositions (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDeathZoneWarningNotification (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDestroyedDevicesIsRepairing (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDrownLevel (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDualGunState (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateDualGunStatus (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateGunMarker (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateMultiGunCollisions (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateOverturnLevel (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updatePersonalDeathZoneWarningNotification (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateQuestProgress (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateResourceAmount (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateSiegeStateStatus (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateTargetVehicleID (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateTargetingInfo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleAmmo (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleAmmoStates (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleClipReloadTime (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleDeathZoneTimer (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleDestroyTimer (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleGunReloadTime (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleHealth (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleOptionalDeviceStatus (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleSetting (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.updateVehicleSettings (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.userSeesWorld (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.vehicle_onAppearanceReady (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.vehicle_onLeaveWorld (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.verifyShooting (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.waitForPlayerChoice (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.aimingInfo (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.autoAimVehicle (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.canMakeDualShot (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.consistentMatrices (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.deviceStates (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.fireInVehicle (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.followTeamID (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.inCharge (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.initCompleted (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isDisableRespawnMode (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isOnArena (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isOwnBarrelUnderWater (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isSimulationSceneActive (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehicleAlive (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehicleDrowning (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isVehicleOverturned (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.isWaitingForShot (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.magneticAutoAimTags (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.target (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.vehicle_highlight.PlayerAvatar.vehicles (Runtime property descriptor)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — INHERITS → BigWorld.Entity (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — INHERITS → ClientChat.ClientChat (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — INHERITS → avatar_components.AvatarObserver.AvatarObserver (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — INHERITS → avatar_components.CombatEquipmentManager.CombatEquipmentManager (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — INHERITS → avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — INHERITS → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — INHERITS → avatar_components.avatar_epic_data.AvatarEpicData (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — INHERITS → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — INHERITS → avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — INHERITS → avatar_components.team_healthbar_mechanic.TeamHealthbarMechanic (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — INHERITS → avatar_components.triggers_controller.TriggersController (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — INHERITS → avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — INHERITS → avatar_components.vehicle_removal_controller.VehicleRemovalController (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.PlayerAvatar — INHERITS → avatar_components.visual_script_controller.VisualScriptController (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem.onAdded (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem.onRemoved (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem — DECLARES_METHOD → battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem.update (Runtime class dictionary)
- battle_royale.cgf_components.vehicle_highlight.VehicleHighlightSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale.cgf_components.vehicle_highlight — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.cgf_components.vehicle_highlight — IMPORTS → CGF (Runtime module namespace reference)
- battle_royale.cgf_components.vehicle_highlight — IMPORTS → GenericComponents (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:50Z | runtime_introspection | Read-only REPL inventory: 280 symbols and 294 relationships.
