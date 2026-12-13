# battle_royale.cgf_components.loot_transparency runtime API

- Module: battle_royale.cgf_components.loot_transparency
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:50Z
- Symbols: 294
- Resources: 0

## Runtime symbols

### battle_royale.cgf_components.loot_transparency

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CGF", 
    "CTRL_MODES", 
    "CTRL_MODE_NAME", 
    "ComponentProperty", 
    "GenericComponents", 
    "IS_CLIENT", 
    "LootSensorComponent", 
    "LootSensorSystem", 
    "LootTransparencyTriggerComponent", 
    "Math", 
    "PlayerAvatar", 
    "Triggers", 
    "absolute_import", 
    "registerComponent"
  ]
}

### battle_royale.cgf_components.loot_transparency.CTRL_MODE_NAME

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

### battle_royale.cgf_components.loot_transparency.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.cgf_components.loot_transparency.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.ComponentProperty"
}

### battle_royale.cgf_components.loot_transparency.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.ComponentProperty"
}

### battle_royale.cgf_components.loot_transparency.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.ComponentProperty"
}

### battle_royale.cgf_components.loot_transparency.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.ComponentProperty"
}

### battle_royale.cgf_components.loot_transparency.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.ComponentProperty"
}

### battle_royale.cgf_components.loot_transparency.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.cgf_components.loot_transparency.LootSensorComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.cgf_components.loot_transparency.LootSensorSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "AreaTriggerAccess", 
    "AvatarActivated", 
    "DynamicModelAccess", 
    "LootSensorActivated", 
    "LootSensorDeactivated", 
    "ParticleAccess", 
    "Reactions", 
    "TransparencyTriggerAccess", 
    "_LOOT_SENSOR_PREFAB", 
    "_LootSensorSystem__changeModelMaterial", 
    "_LootSensorSystem__changeParticleProperies", 
    "_LootSensorSystem__onEnter", 
    "_LootSensorSystem__onExit", 
    "_SENSOR_CTRL_MODES", 
    "onAdded", 
    "onAvatarAdded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale.cgf_components.loot_transparency.LootSensorSystem._LootSensorSystem__changeModelMaterial

- Kind: method
- Signature: (self, model, materialName, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.LootSensorSystem"
}

### battle_royale.cgf_components.loot_transparency.LootSensorSystem._LootSensorSystem__changeParticleProperies

- Kind: method
- Signature: (self, particle, opacity, emissionRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.LootSensorSystem"
}

### battle_royale.cgf_components.loot_transparency.LootSensorSystem._LootSensorSystem__onEnter

- Kind: method
- Signature: (self, who, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.LootSensorSystem"
}

### battle_royale.cgf_components.loot_transparency.LootSensorSystem._LootSensorSystem__onExit

- Kind: method
- Signature: (self, who, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.LootSensorSystem"
}

### battle_royale.cgf_components.loot_transparency.LootSensorSystem.onAdded

- Kind: method
- Signature: (self, lootSensor, triggerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.LootSensorSystem"
}

### battle_royale.cgf_components.loot_transparency.LootSensorSystem.onAvatarAdded

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.LootSensorSystem"
}

### battle_royale.cgf_components.loot_transparency.LootSensorSystem.onRemoved

- Kind: method
- Signature: (self, lootSensor, triggerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.LootSensorSystem"
}

### battle_royale.cgf_components.loot_transparency.LootSensorSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.LootSensorSystem"
}

### battle_royale.cgf_components.loot_transparency.LootTransparencyTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "alphaColor", 
    "alphaEmissionRate", 
    "alphaOpacity", 
    "baseColor", 
    "baseEmissionRate", 
    "baseOpacity", 
    "domain", 
    "editorTitle", 
    "group", 
    "model", 
    "modelMaterial", 
    "particles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar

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

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__clearTimedOutShooting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction

- Kind: method
- Signature: (self, vehicleID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait

- Kind: method
- Signature: (self, vehicleID, callback, waitCallsLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__destroyGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__doCmd

- Kind: method
- Signature: (self, doCmdMethod, cmd, callback, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode

- Kind: method
- Signature: (self, value, enableAiming)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__dumpVehicleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getLeftTime

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks

- Kind: method
- Signature: (self, deviceName, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus

- Kind: method
- Signature: (self, entity, isFocused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__gunDamagedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__initGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__initGunRotator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__makeScreenShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onArenaPeriodChange

- Kind: method
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onInitStepCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated

- Kind: method
- Signature: (self, vehicleID, newState, timeToNextState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onTimedOutCharge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__processVehicleAmmo

- Kind: method
- Signature: (self, vehicleID, compactDescr, quantity, quantityInClip, _, __, ___)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__processVehicleEquipments

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__reloadGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__reportClientStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__reportLag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__setIsOnArena

- Kind: method
- Signature: (self, onArena)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__showTimedOutShooting

- Kind: method
- Signature: (self, shotParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__startGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__startWaitingForCharge

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__startWaitingForShot

- Kind: method
- Signature: (self, shotParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__tryChargeCallback

- Kind: method
- Signature: (self, chargeActionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__tryShootCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__updateVehicleSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__updateVehicleStatus

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__verifyShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual

- Kind: method
- Signature: (self, vehicle, resetControllers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt

- Kind: method
- Signature: (self, cmd, int1, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt2

- Kind: method
- Signature: (self, cmd, int1, int2, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt2Str

- Kind: method
- Signature: (self, cmd, int1, int2, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt3

- Kind: method
- Signature: (self, cmd, int1, int2, int3, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt3Str

- Kind: method
- Signature: (self, cmd, int1, int2, int3, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt4

- Kind: method
- Signature: (self, cmd, int1, int2, int3, int4, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdIntArr

- Kind: method
- Signature: (self, cmd, arr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdIntArrStrArr

- Kind: method
- Signature: (self, cmd, intArr, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdIntStr

- Kind: method
- Signature: (self, cmd, int1, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdNoArgs

- Kind: method
- Signature: (self, cmd, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdStr

- Kind: method
- Signature: (self, cmd, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdStrArr

- Kind: method
- Signature: (self, cmd, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._mautorepair_original_on_enter_world

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._mautorepair_original_on_leave_world

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._mod_mring_xray50m_original_on_enter_world

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._mod_mring_xray50m_original_on_leave_world

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._mtvm_original_on_enter_world

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._mtvm_original_on_leave_world

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._vegcam_original_enter

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar._vegcam_original_leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.activateGoodie

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.addBotToArena

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.addBotToArenaEx

- Kind: method
- Signature: (self, vehicleTypeName, team, *moduleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.addOrRemoveMarkerTo

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.aimingInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.autoAim

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.autoAimVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.banUnbanUser

- Kind: method
- Signature: (self, accountDBID, restrType, banPeriod, reason, isBan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.battleEventsSummary

- Kind: method
- Signature: (self, summary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.beforeSetupUpdate

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.canMakeDualShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.cancelChargeCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.cancelShootingCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.cancelWaitingForShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.change_rank_xp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.consistentMatrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.controlAnotherVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.deviceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.dropStopUntilFireMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.enableOwnVehicleAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.enableServerAim

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.enemySPGHit

- Kind: method
- Signature: (self, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.enemySPGShotSound

- Kind: method
- Signature: (self, shooterPosition, targetPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.explodeProjectile

- Kind: method
- Signature: (self, shotID, effectsIndex, prefabEffIndex, effectMaterialIndex, shellTypeIdx, shellCaliber, endPoint, velocityDir, speed, damagedDestructibles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.fireInVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.flGetAbilitiesProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.followTeamID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getAttachedVehicleTurretMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getForcedGuiControlModeFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleHullAimingPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehiclePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleShotDispersionAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleSpeeds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleStabilisedMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getVehicleAttached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.getVehicleDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.handleVehicleCollidedVehicle

- Kind: method
- Signature: (self, vehA, vehB, hitPt, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.hasBonusCap

- Kind: method
- Signature: (self, bonusCap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.hotReloadCGF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.inCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.initCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.initSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isDisableRespawnMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isForcedGuiControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isOnArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isOwnBarrelUnderWater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isPlayerInSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isSimulationSceneActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isSynchronized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehicleAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehicleDrowning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehicleMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehicleOverturned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehiclesColorized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.isWaitingForShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.killEngine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.leaveArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.loadPrerequisites

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.logBattleLoadingFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.logXMPPEvents

- Kind: method
- Signature: (self, intArr, strArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.magneticAutoAimTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.makeDefaultAvatarShotParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.makeDenunciation

- Kind: method
- Signature: (self, violatorID, topicID, violatorKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.makeVehicleMovementCommandByKeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.messenger_onActionByServer_chat2

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.modifyPlayerRelations

- Kind: method
- Signature: (self, targetVehicleID, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.moveVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.moveVehicleByCurrentKeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.muteSounds

- Kind: method
- Signature: (self, newMuteSounds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onAutoAimVehicleLost

- Kind: method
- Signature: (self, lossReasonFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onBattleEvents

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onCmdResponse

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onCmdResponseExt

- Kind: method
- Signature: (self, requestID, resultID, errorStr, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onCollisionWithVehicle

- Kind: method
- Signature: (self, point, energy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onFrictionWithVehicle

- Kind: method
- Signature: (self, otherID, frictionPoint, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onIGRTypeChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onKickedFromArena

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onLockTarget

- Kind: method
- Signature: (self, state, playVoiceNotifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onLoginToCellFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onObservedByEnemy

- Kind: method
- Signature: (self, vehicleID, detectionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onPrereqsLoaded

- Kind: method
- Signature: (self, resNames, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onRandomEvent

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onRankUpdated

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onRepairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onRoundFinished

- Kind: method
- Signature: (self, winnerTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSightPointerEnemySpotted

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSightPointerInSectorChanged

- Kind: method
- Signature: (self, isScanning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSightPointerVehicleDetected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSpaceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onStreamComplete

- Kind: method
- Signature: (self, streamID, desc, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onUnitCallOk

- Kind: method
- Signature: (self, requestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onUnitError

- Kind: method
- Signature: (self, requestID, curUnitMgrID, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.physicModeChanged

- Kind: method
- Signature: (self, newMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.playSoundIfNotMuted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.predictVehicleSetting

- Kind: method
- Signature: (self, vehicleID, code, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.processInvitations

- Kind: method
- Signature: (self, invitations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.projectileMover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.receiveAccountStats

- Kind: method
- Signature: (self, requestID, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.receiveBattleResults

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.receiveEmptyBattleResults

- Kind: method
- Signature: (self, _isSuccess, _data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.receiveNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.receivePhysicsDebugInfo

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.redrawVehicleOnRespawn

- Kind: method
- Signature: (self, vehicleID, newVehCompactDescr, newVehOutfitCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.reloadPlans

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.replenishAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.requestAccountStats

- Kind: method
- Signature: (self, names, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.requestToken

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.resetVehicleAmmo

- Kind: method
- Signature: (self, oldCompactDescr, newCompactDescr, quantity, stage, timeRemaining, totalTime, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.selectPlayer

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.setClientReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.setComponentsVisibility

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.setForcedGuiControlMode

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.setIsObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.setPlayerReadyToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.setProjectilesPause

- Kind: method
- Signature: (self, isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.setUpdatedGoodiesSnapshot

- Kind: method
- Signature: (self, updatedSnapshot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.setVehicleOverturned

- Kind: method
- Signature: (self, isOverturned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_isGunLocked

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_observableTeamID

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_ownVehicleAuxPhysicsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_ownVehicleGear

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_ownVehicleHullAimingPitchPacked

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_playerVehicleID

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.shoot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.shootDualGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.showDevelopmentInfo

- Kind: method
- Signature: (self, code, arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.showOtherVehicleDamagedDevices

- Kind: method
- Signature: (self, vehicleID, damagedExtras, destroyedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.showOwnVehicleHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, crits, isBlocked, isShellHE, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.showShotResults

- Kind: method
- Signature: (self, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.showTracer

- Kind: method
- Signature: (self, shooterID, shotID, isRicochet, effectsIndex, prefabEffIndex, shellTypeIdx, shellCaliber, refStartPoint, velocity, gravity, maxShotDist, gunIndex, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.showVehicleDamageInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.showVehicleError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.startResurrecting

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.startWaitingForShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.stopSetupSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.stopTracer

- Kind: method
- Signature: (self, shotID, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.storeClientCtx

- Kind: method
- Signature: (self, clientCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.syncVehicleAttrs

- Kind: method
- Signature: (self, vehicleID, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.targetBlur

- Kind: method
- Signature: (self, prevEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.targetFocus

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.teleportVehicle

- Kind: method
- Signature: (self, position, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.tuneupVehicle

- Kind: method
- Signature: (self, jsonStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.tuneupVehiclePhysics

- Kind: method
- Signature: (self, jsonStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.update

- Kind: method
- Signature: (self, pickledDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateArena

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateBurnoutUnavailable

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateBurnoutWarning

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateCarriedFlagPositions

- Kind: method
- Signature: (self, flagIDs, positions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDeathZoneWarningNotification

- Kind: method
- Signature: (self, enable, playerEntering, strikeTime, waveDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDestroyedDevicesIsRepairing

- Kind: method
- Signature: (self, vehicleID, extraIndex, progress, timeLeft, repairMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDrownLevel

- Kind: method
- Signature: (self, vehicleID, level, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDualGunState

- Kind: method
- Signature: (self, vehicleID, activeGun, gunStates, cooldownTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDualGunStatus

- Kind: method
- Signature: (self, vehicleID, status, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateGunMarker

- Kind: method
- Signature: (self, vehicleID, shotPos, shotVec, dispersionAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateMultiGunCollisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateOverturnLevel

- Kind: method
- Signature: (self, vehicleID, level, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updatePersonalDeathZoneWarningNotification

- Kind: method
- Signature: (self, visible, strikeDelay, launchTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateQuestProgress

- Kind: method
- Signature: (self, questID, progressesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateResourceAmount

- Kind: method
- Signature: (self, resourcePointID, newAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateSiegeStateStatus

- Kind: method
- Signature: (self, vehicleID, status, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateTargetVehicleID

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateTargetingInfo

- Kind: method
- Signature: (self, entityId, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed, shotDispMultiplierFactor, gunShotDispersionFactorsTurretRotation, chassisShotDispersionFactorsMovement, chassisShotDispersionFactorsRotation, gunShotDispersionFactorsAfterShot, aimingTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleAmmo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleAmmoStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleClipReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleDeathZoneTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleDestroyTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleGunReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, health, deathReasonID, isCrewActive, isRespawn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleOptionalDeviceStatus

- Kind: method
- Signature: (self, vehicleID, deviceID, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, vehicleID, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleSetting

- Kind: method
- Signature: (self, vehicleID, code, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleSettings

- Kind: method
- Signature: (self, vehicleSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.userSeesWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.vehicle_onAppearanceReady

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.vehicle_onLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.verifyShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.PlayerAvatar.waitForPlayerChoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.cgf_components.loot_transparency.PlayerAvatar"
}

### battle_royale.cgf_components.loot_transparency.registerComponent

- Kind: function
- Signature: (cls)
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

- battle_royale.cgf_components.loot_transparency.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.ComponentProperty — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.ComponentProperty — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.ComponentProperty.index (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.ComponentProperty — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.ComponentProperty — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.ComponentProperty.name (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.ComponentProperty — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.LootSensorComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.LootSensorSystem._LootSensorSystem__changeModelMaterial (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.LootSensorSystem._LootSensorSystem__changeParticleProperies (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.LootSensorSystem._LootSensorSystem__onEnter (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.LootSensorSystem._LootSensorSystem__onExit (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.LootSensorSystem.onAdded (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.LootSensorSystem.onAvatarAdded (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.LootSensorSystem.onRemoved (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.LootSensorSystem.update (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.LootSensorSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.LootTransparencyTriggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__clearTimedOutShooting (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__destroyGUI (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__doCmd (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__dumpVehicleState (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getLeftTime (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getRequestID (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__gunDamagedSound (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__initGUI (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__initGunRotator (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__makeScreenShot (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onAction (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onArenaPeriodChange (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onInitStepCompleted (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onTimedOutCharge (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__processVehicleAmmo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__processVehicleEquipments (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__reloadGUI (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__reportClientStats (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__reportLag (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__setIsOnArena (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__showTimedOutShooting (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__startGUI (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__startVehicleVisual (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__startWaitingForCharge (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__startWaitingForShot (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__tryChargeCallback (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__tryShootCallback (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__updateVehicleSetting (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__updateVehicleStatus (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__verifyShooting (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt2 (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt2Str (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt3 (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt3Str (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdInt4 (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdIntArr (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdIntArrStrArr (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdIntStr (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdNoArgs (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdStr (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._doCmdStrArr (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._mautorepair_original_on_enter_world (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._mautorepair_original_on_leave_world (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._mod_mring_xray50m_original_on_enter_world (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._mod_mring_xray50m_original_on_leave_world (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._mtvm_original_on_enter_world (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._mtvm_original_on_leave_world (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._update (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._vegcam_original_enter (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar._vegcam_original_leave (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.activateGoodie (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.addBotToArena (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.addBotToArenaEx (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.addOrRemoveMarkerTo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.autoAim (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.banUnbanUser (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.battleEventsSummary (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.beforeSetupUpdate (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.cancelChargeCB (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.cancelShootingCB (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.cancelWaitingForShot (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.change_rank_xp (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.controlAnotherVehicle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.dropStopUntilFireMode (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.enableOwnVehicleAutorotation (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.enableServerAim (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.enemySPGHit (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.enemySPGShotSound (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.explodeProjectile (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.flGetAbilitiesProperties (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.getAttachedVehicleTurretMatrix (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.getForcedGuiControlModeFlags (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleHullAimingPitch (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleMatrix (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehiclePosition (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleShotDispersionAngle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleSpeeds (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.getOwnVehicleStabilisedMatrix (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.getVehicleAttached (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.getVehicleDescriptor (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.handleKey (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.handleKeyEvent (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.handleVehicleCollidedVehicle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.hasBonusCap (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.hotReloadCGF (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.initSpace (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.isForcedGuiControlMode (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.isObserver (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.isPlayerInSquad (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.isSynchronized (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehicleMoving (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehiclesColorized (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.killEngine (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.leaveArena (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.loadPrerequisites (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.logBattleLoadingFinished (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.logXMPPEvents (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.makeDefaultAvatarShotParams (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.makeDenunciation (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.makeVehicleMovementCommandByKeys (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.messenger_onActionByServer_chat2 (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.modifyPlayerRelations (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.moveVehicle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.moveVehicleByCurrentKeys (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.muteSounds (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onAutoAimVehicleLost (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onBattleEvents (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onBecomeNonPlayer (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onBecomePlayer (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onCmdResponse (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onCmdResponseExt (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onCollisionWithVehicle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onDynamicComponentCreated (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onEnterWorld (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onFrictionWithVehicle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onIGRTypeChanged (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onKickedFromArena (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onKickedFromServer (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onLeaveWorld (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onLockTarget (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onLoginToCellFailed (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onObservedByEnemy (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onPrereqsLoaded (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onRandomEvent (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onRankUpdated (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onRepairPointAction (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onRoundFinished (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSightPointerEnemySpotted (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSightPointerInSectorChanged (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSightPointerVehicleDetected (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSpaceLoaded (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onStreamComplete (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onSwitchViewpoint (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onTokenReceived (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onUnitCallOk (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onUnitError (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.onVehicleChanged (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.physicModeChanged (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.playSoundIfNotMuted (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.predictVehicleSetting (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.prerequisites (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.processInvitations (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.projectileMover (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.receiveAccountStats (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.receiveBattleResults (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.receiveEmptyBattleResults (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.receiveNotification (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.receivePhysicsDebugInfo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.redrawVehicleOnRespawn (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.reload (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.reloadPlans (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.replenishAmmo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.requestAccountStats (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.requestToken (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.resetVehicleAmmo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.selectPlayer (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.setClientReady (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.setComponentsVisibility (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.setForcedGuiControlMode (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.setIsObserver (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.setPlayerReadyToBattle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.setProjectilesPause (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.setUpdatedGoodiesSnapshot (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.setVehicleOverturned (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_isGunLocked (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_observableTeamID (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_ownVehicleAuxPhysicsData (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_ownVehicleGear (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_ownVehicleHullAimingPitchPacked (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.set_playerVehicleID (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.shoot (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.shootDualGun (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.showDevelopmentInfo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.showOtherVehicleDamagedDevices (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.showOwnVehicleHitDirection (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.showShotResults (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.showTracer (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.showVehicleDamageInfo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.showVehicleError (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.startResurrecting (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.startWaitingForShot (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.stopSetupSelection (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.stopTracer (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.storeClientCtx (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.syncVehicleAttrs (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.targetBlur (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.targetFocus (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.teleportVehicle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.tuneupVehicle (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.tuneupVehiclePhysics (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.update (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateArena (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateBurnoutUnavailable (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateBurnoutWarning (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateCarriedFlagPositions (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDeathZoneWarningNotification (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDestroyedDevicesIsRepairing (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDrownLevel (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDualGunState (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateDualGunStatus (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateGunMarker (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateMultiGunCollisions (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateOverturnLevel (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updatePersonalDeathZoneWarningNotification (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateQuestProgress (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateResourceAmount (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateSiegeStateStatus (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateTargetVehicleID (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateTargetingInfo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleAmmo (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleAmmoStates (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleClipReloadTime (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleDeathZoneTimer (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleDestroyTimer (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleGunReloadTime (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleHealth (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleOptionalDeviceStatus (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleSetting (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.updateVehicleSettings (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.userSeesWorld (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.vehicle_onAppearanceReady (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.vehicle_onLeaveWorld (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.verifyShooting (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_METHOD → battle_royale.cgf_components.loot_transparency.PlayerAvatar.waitForPlayerChoice (Runtime class dictionary)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.aimingInfo (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.autoAimVehicle (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.canMakeDualShot (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.consistentMatrices (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.deviceStates (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.fireInVehicle (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.followTeamID (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.inCharge (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.initCompleted (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.isDisableRespawnMode (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.isOnArena (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.isOwnBarrelUnderWater (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.isSimulationSceneActive (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehicleAlive (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehicleDrowning (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.isVehicleOverturned (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.isWaitingForShot (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.magneticAutoAimTags (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.target (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — DECLARES_PROPERTY → battle_royale.cgf_components.loot_transparency.PlayerAvatar.vehicles (Runtime property descriptor)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — INHERITS → BigWorld.Entity (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — INHERITS → ClientChat.ClientChat (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — INHERITS → avatar_components.AvatarObserver.AvatarObserver (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — INHERITS → avatar_components.CombatEquipmentManager.CombatEquipmentManager (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — INHERITS → avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — INHERITS → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — INHERITS → avatar_components.avatar_epic_data.AvatarEpicData (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — INHERITS → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — INHERITS → avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — INHERITS → avatar_components.team_healthbar_mechanic.TeamHealthbarMechanic (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — INHERITS → avatar_components.triggers_controller.TriggersController (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — INHERITS → avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — INHERITS → avatar_components.vehicle_removal_controller.VehicleRemovalController (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency.PlayerAvatar — INHERITS → avatar_components.visual_script_controller.VisualScriptController (Runtime class __bases__)
- battle_royale.cgf_components.loot_transparency — IMPORTS → CGF (Runtime module namespace reference)
- battle_royale.cgf_components.loot_transparency — IMPORTS → GenericComponents (Runtime module namespace reference)
- battle_royale.cgf_components.loot_transparency — IMPORTS → Math (Runtime module namespace reference)
- battle_royale.cgf_components.loot_transparency — IMPORTS → Triggers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:50Z | runtime_introspection | Read-only REPL inventory: 294 symbols and 308 relationships.
