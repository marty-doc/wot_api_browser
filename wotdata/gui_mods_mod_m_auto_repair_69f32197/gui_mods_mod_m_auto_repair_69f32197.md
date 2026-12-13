# gui.mods.mod_m_auto_repair runtime API

- Module: gui.mods.mod_m_auto_repair
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:29Z
- Symbols: 336
- Resources: 0

## Runtime symbols

### gui.mods.mod_m_auto_repair

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AutoTrackRepair", 
    "BigWorld", 
    "CHECK_INTERVAL", 
    "DAMAGED_MODULE_STATES", 
    "EXTINGUISHER_TAG", 
    "IBattleSessionProvider", 
    "MANUAL_EXTINGUISHER_ID", 
    "PlayerAvatar", 
    "REPAIR_EQUIPMENT_IDS", 
    "REPAIR_TAG", 
    "TRACK_STATES", 
    "WAIT_INTERVAL", 
    "_mautorepair_on_enter_world", 
    "_mautorepair_on_leave_world", 
    "auto_repair_mod", 
    "dependency"
  ]
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_find_equipment_keys", 
    "_fire_state", 
    "_get_controller", 
    "_get_damaged_modules", 
    "_get_player_vehicle", 
    "_is_on_arena", 
    "_read_flag", 
    "_scan_equipment", 
    "_schedule", 
    "_stop_monitoring", 
    "_tick", 
    "_try_extinguish", 
    "_try_repair", 
    "_use_equipment", 
    "reset", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._find_equipment_keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._fire_state

- Kind: method
- Signature: (player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._get_controller

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._get_damaged_modules

- Kind: method
- Signature: (player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._get_player_vehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._is_on_arena

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._read_flag

- Kind: method
- Signature: (obj, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._scan_equipment

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._schedule

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._stop_monitoring

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._try_extinguish

- Kind: method
- Signature: (self, player, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._try_repair

- Kind: method
- Signature: (self, player, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair._use_equipment

- Kind: method
- Signature: (player, controller, keys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.AutoTrackRepair.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

### gui.mods.mod_m_auto_repair.CHECK_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_auto_repair.EXTINGUISHER_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider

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

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.IBattleSessionProvider"
}

### gui.mods.mod_m_auto_repair.MANUAL_EXTINGUISHER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar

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

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__clearTimedOutShooting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction

- Kind: method
- Signature: (self, vehicleID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait

- Kind: method
- Signature: (self, vehicleID, callback, waitCallsLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__destroyGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__doCmd

- Kind: method
- Signature: (self, doCmdMethod, cmd, callback, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode

- Kind: method
- Signature: (self, value, enableAiming)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__dumpVehicleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getLeftTime

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks

- Kind: method
- Signature: (self, deviceName, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus

- Kind: method
- Signature: (self, entity, isFocused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__gunDamagedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__initGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__initGunRotator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__makeScreenShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onArenaPeriodChange

- Kind: method
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onInitStepCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated

- Kind: method
- Signature: (self, vehicleID, newState, timeToNextState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onTimedOutCharge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__processVehicleAmmo

- Kind: method
- Signature: (self, vehicleID, compactDescr, quantity, quantityInClip, _, __, ___)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__processVehicleEquipments

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reloadGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reportClientStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reportLag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__setIsOnArena

- Kind: method
- Signature: (self, onArena)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__showTimedOutShooting

- Kind: method
- Signature: (self, shotParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startWaitingForCharge

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startWaitingForShot

- Kind: method
- Signature: (self, shotParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__tryChargeCallback

- Kind: method
- Signature: (self, chargeActionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__tryShootCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateVehicleSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateVehicleStatus

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__verifyShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual

- Kind: method
- Signature: (self, vehicle, resetControllers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt

- Kind: method
- Signature: (self, cmd, int1, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt2

- Kind: method
- Signature: (self, cmd, int1, int2, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt2Str

- Kind: method
- Signature: (self, cmd, int1, int2, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt3

- Kind: method
- Signature: (self, cmd, int1, int2, int3, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt3Str

- Kind: method
- Signature: (self, cmd, int1, int2, int3, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt4

- Kind: method
- Signature: (self, cmd, int1, int2, int3, int4, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntArr

- Kind: method
- Signature: (self, cmd, arr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntArrStrArr

- Kind: method
- Signature: (self, cmd, intArr, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntStr

- Kind: method
- Signature: (self, cmd, int1, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdNoArgs

- Kind: method
- Signature: (self, cmd, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdStr

- Kind: method
- Signature: (self, cmd, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdStrArr

- Kind: method
- Signature: (self, cmd, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._mautorepair_original_on_enter_world

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._mautorepair_original_on_leave_world

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._mod_mring_xray50m_original_on_enter_world

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._mod_mring_xray50m_original_on_leave_world

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._mtvm_original_on_enter_world

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._mtvm_original_on_leave_world

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._vegcam_original_enter

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar._vegcam_original_leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.activateGoodie

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.addBotToArena

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.addBotToArenaEx

- Kind: method
- Signature: (self, vehicleTypeName, team, *moduleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.addOrRemoveMarkerTo

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.aimingInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.autoAim

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.autoAimVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.banUnbanUser

- Kind: method
- Signature: (self, accountDBID, restrType, banPeriod, reason, isBan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.battleEventsSummary

- Kind: method
- Signature: (self, summary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.beforeSetupUpdate

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.canMakeDualShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.cancelChargeCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.cancelShootingCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.cancelWaitingForShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.change_rank_xp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.consistentMatrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.controlAnotherVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.deviceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.dropStopUntilFireMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.enableOwnVehicleAutorotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.enableServerAim

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.enemySPGHit

- Kind: method
- Signature: (self, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.enemySPGShotSound

- Kind: method
- Signature: (self, shooterPosition, targetPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.explodeProjectile

- Kind: method
- Signature: (self, shotID, effectsIndex, prefabEffIndex, effectMaterialIndex, shellTypeIdx, shellCaliber, endPoint, velocityDir, speed, damagedDestructibles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.fireInVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.flGetAbilitiesProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.followTeamID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getAttachedVehicleTurretMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getForcedGuiControlModeFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleHullAimingPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehiclePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleShotDispersionAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleSpeeds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleStabilisedMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getVehicleAttached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.getVehicleDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.handleVehicleCollidedVehicle

- Kind: method
- Signature: (self, vehA, vehB, hitPt, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.hasBonusCap

- Kind: method
- Signature: (self, bonusCap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.hotReloadCGF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.inCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.initCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.initSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isDisableRespawnMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isForcedGuiControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isOnArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isOwnBarrelUnderWater

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isPlayerInSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isSimulationSceneActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isSynchronized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleDrowning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleOverturned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isVehiclesColorized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.isWaitingForShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.killEngine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.leaveArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.loadPrerequisites

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.logBattleLoadingFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.logXMPPEvents

- Kind: method
- Signature: (self, intArr, strArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.magneticAutoAimTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.makeDefaultAvatarShotParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.makeDenunciation

- Kind: method
- Signature: (self, violatorID, topicID, violatorKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.makeVehicleMovementCommandByKeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.messenger_onActionByServer_chat2

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.modifyPlayerRelations

- Kind: method
- Signature: (self, targetVehicleID, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.moveVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.moveVehicleByCurrentKeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.muteSounds

- Kind: method
- Signature: (self, newMuteSounds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onAutoAimVehicleLost

- Kind: method
- Signature: (self, lossReasonFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onBattleEvents

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onCmdResponse

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onCmdResponseExt

- Kind: method
- Signature: (self, requestID, resultID, errorStr, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onCollisionWithVehicle

- Kind: method
- Signature: (self, point, energy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onFrictionWithVehicle

- Kind: method
- Signature: (self, otherID, frictionPoint, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onIGRTypeChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onKickedFromArena

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onLockTarget

- Kind: method
- Signature: (self, state, playVoiceNotifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onLoginToCellFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onObservedByEnemy

- Kind: method
- Signature: (self, vehicleID, detectionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onPrereqsLoaded

- Kind: method
- Signature: (self, resNames, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onRandomEvent

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onRankUpdated

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onRepairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onRoundFinished

- Kind: method
- Signature: (self, winnerTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerEnemySpotted

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerInSectorChanged

- Kind: method
- Signature: (self, isScanning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerVehicleDetected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onSpaceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onStreamComplete

- Kind: method
- Signature: (self, streamID, desc, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onUnitCallOk

- Kind: method
- Signature: (self, requestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onUnitError

- Kind: method
- Signature: (self, requestID, curUnitMgrID, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.physicModeChanged

- Kind: method
- Signature: (self, newMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.playSoundIfNotMuted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.predictVehicleSetting

- Kind: method
- Signature: (self, vehicleID, code, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.processInvitations

- Kind: method
- Signature: (self, invitations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.projectileMover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.receiveAccountStats

- Kind: method
- Signature: (self, requestID, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.receiveBattleResults

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.receiveEmptyBattleResults

- Kind: method
- Signature: (self, _isSuccess, _data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.receiveNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.receivePhysicsDebugInfo

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.redrawVehicleOnRespawn

- Kind: method
- Signature: (self, vehicleID, newVehCompactDescr, newVehOutfitCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.reloadPlans

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.replenishAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.requestAccountStats

- Kind: method
- Signature: (self, names, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.requestToken

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.resetVehicleAmmo

- Kind: method
- Signature: (self, oldCompactDescr, newCompactDescr, quantity, stage, timeRemaining, totalTime, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.selectPlayer

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.setClientReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.setComponentsVisibility

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.setForcedGuiControlMode

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.setIsObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.setPlayerReadyToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.setProjectilesPause

- Kind: method
- Signature: (self, isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.setUpdatedGoodiesSnapshot

- Kind: method
- Signature: (self, updatedSnapshot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.setVehicleOverturned

- Kind: method
- Signature: (self, isOverturned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_isGunLocked

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_observableTeamID

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleAuxPhysicsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleGear

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleHullAimingPitchPacked

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.set_playerVehicleID

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.shoot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.shootDualGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.showDevelopmentInfo

- Kind: method
- Signature: (self, code, arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.showOtherVehicleDamagedDevices

- Kind: method
- Signature: (self, vehicleID, damagedExtras, destroyedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.showOwnVehicleHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, crits, isBlocked, isShellHE, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.showShotResults

- Kind: method
- Signature: (self, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.showTracer

- Kind: method
- Signature: (self, shooterID, shotID, isRicochet, effectsIndex, prefabEffIndex, shellTypeIdx, shellCaliber, refStartPoint, velocity, gravity, maxShotDist, gunIndex, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.showVehicleDamageInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.showVehicleError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.startResurrecting

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.startWaitingForShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.stopSetupSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.stopTracer

- Kind: method
- Signature: (self, shotID, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.storeClientCtx

- Kind: method
- Signature: (self, clientCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.syncVehicleAttrs

- Kind: method
- Signature: (self, vehicleID, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.targetBlur

- Kind: method
- Signature: (self, prevEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.targetFocus

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.teleportVehicle

- Kind: method
- Signature: (self, position, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.tuneupVehicle

- Kind: method
- Signature: (self, jsonStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.tuneupVehiclePhysics

- Kind: method
- Signature: (self, jsonStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.update

- Kind: method
- Signature: (self, pickledDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateArena

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateBurnoutUnavailable

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateBurnoutWarning

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateCarriedFlagPositions

- Kind: method
- Signature: (self, flagIDs, positions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateDeathZoneWarningNotification

- Kind: method
- Signature: (self, enable, playerEntering, strikeTime, waveDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateDestroyedDevicesIsRepairing

- Kind: method
- Signature: (self, vehicleID, extraIndex, progress, timeLeft, repairMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateDrownLevel

- Kind: method
- Signature: (self, vehicleID, level, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateDualGunState

- Kind: method
- Signature: (self, vehicleID, activeGun, gunStates, cooldownTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateDualGunStatus

- Kind: method
- Signature: (self, vehicleID, status, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateGunMarker

- Kind: method
- Signature: (self, vehicleID, shotPos, shotVec, dispersionAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible

- Kind: method
- Signature: (self, vehicleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateMultiGunCollisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateOverturnLevel

- Kind: method
- Signature: (self, vehicleID, level, times)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updatePersonalDeathZoneWarningNotification

- Kind: method
- Signature: (self, visible, strikeDelay, launchTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateQuestProgress

- Kind: method
- Signature: (self, questID, progressesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateResourceAmount

- Kind: method
- Signature: (self, resourcePointID, newAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateSiegeStateStatus

- Kind: method
- Signature: (self, vehicleID, status, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateTargetVehicleID

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateTargetingInfo

- Kind: method
- Signature: (self, entityId, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed, shotDispMultiplierFactor, gunShotDispersionFactorsTurretRotation, chassisShotDispersionFactorsMovement, chassisShotDispersionFactorsRotation, gunShotDispersionFactorsAfterShot, aimingTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleAmmo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleAmmoStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleClipReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleDeathZoneTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleDestroyTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleGunReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, health, deathReasonID, isCrewActive, isRespawn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleOptionalDeviceStatus

- Kind: method
- Signature: (self, vehicleID, deviceID, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, vehicleID, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleSetting

- Kind: method
- Signature: (self, vehicleID, code, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleSettings

- Kind: method
- Signature: (self, vehicleSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.userSeesWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.vehicle_onAppearanceReady

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.vehicle_onLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.verifyShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.PlayerAvatar.waitForPlayerChoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mods.mod_m_auto_repair.PlayerAvatar"
}

### gui.mods.mod_m_auto_repair.REPAIR_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods.mod_m_auto_repair.WAIT_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.mods.mod_m_auto_repair._mautorepair_on_enter_world

- Kind: function
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_auto_repair._mautorepair_on_leave_world

- Kind: function
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.mod_m_auto_repair.auto_repair_mod

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_battle_active", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_last_repair_signature", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_extinguisher_keys", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_running", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_vehicle", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_callback_id", 
      "type": "__builtin__.long"
    }, 
    {
      "name": "_player", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_repair_keys", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.mods.mod_m_auto_repair.AutoTrackRepair"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._find_equipment_keys (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._fire_state (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._get_controller (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._get_damaged_modules (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._get_player_vehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._is_on_arena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._read_flag (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._scan_equipment (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._schedule (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._stop_monitoring (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._tick (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._try_extinguish (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._try_repair (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair._use_equipment (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair.reset (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair.start (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — DECLARES_METHOD → gui.mods.mod_m_auto_repair.AutoTrackRepair.stop (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.AutoTrackRepair — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.start (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_METHOD → gui.mods.mod_m_auto_repair.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__applyTimeAndWeatherSettings (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__cancelWaitingForCharge (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__clearTimedOutShooting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__controlAnotherVehicleAfteraction (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__controlAnotherVehicleWait (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__couldToggleGUIVisibility (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__createFakeCameraMatrix (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__destroyGUI (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__doCmd (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__doSetForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__dumpVehicleState (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getAdditiveShotDispersionFactor (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getBattleEventsAdditionalData (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getDetailedVehicleDescriptor (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getLeftTime (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getRequestID (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__getSoundTypeForTracks (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__guiSetTargetInFocus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__gunDamagedSound (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__initGUI (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__initGunRotator (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isGuiCtrlModeMovingDisabled (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isOwnBarrelUnderWater (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__isOwnVehicleSwitchingSiegeMode (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__makeScreenShot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onAction (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onArenaPeriodChange (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onArenaVehicleKilled (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onInitStepCompleted (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onSetOwnVehicleAuxPhysicsData (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onSiegeStateUpdated (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onTimedOutCharge (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onVehicleInfoAddedForStartVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__onVehiclesListUpdatedForStartVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__playOwnVehicleAutorotationSound (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__processVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__processVehicleEquipments (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reloadGUI (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reportClientStats (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__reportLag (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__setIsOnArena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__showDamageIconAndPlaySound (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__showTimedOutShooting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startGUI (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startVehicleVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startWaitingForCharge (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__startWaitingForShot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__tryChargeCallback (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__tryShootCallback (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateCruiseControlPanel (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateVehicleSetting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__updateVehicleStatus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__verifyShooting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._PlayerAvatar__waitVehicleInfoForStartVisual (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt2 (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt2Str (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt3 (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt3Str (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdInt4 (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntArr (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntArrStrArr (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdIntStr (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdNoArgs (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdStr (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._doCmdStrArr (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._mautorepair_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._mautorepair_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._mod_mring_xray50m_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._mod_mring_xray50m_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._mtvm_original_on_enter_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._mtvm_original_on_leave_world (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._update (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._vegcam_original_enter (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar._vegcam_original_leave (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.activateGoodie (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.addBotToArena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.addBotToArenaEx (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.addOrRemoveMarkerTo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.autoAim (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.banUnbanUser (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.battleEventsSummary (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.beforeSetupUpdate (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.cancelChargeCB (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.cancelShootingCB (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.cancelWaitingForShot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.change_rank_xp (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.controlAnotherVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.dropStopUntilFireMode (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.enableOwnVehicleAutorotation (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.enableServerAim (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.enemySPGHit (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.enemySPGShotSound (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.explodeProjectile (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.flGetAbilitiesProperties (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getAttachedVehicleTurretMatrix (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getForcedGuiControlModeFlags (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleHullAimingPitch (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleMatrix (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehiclePosition (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleShotDispersionAngle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleSpeeds (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getOwnVehicleStabilisedMatrix (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getVehicleAttached (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.getVehicleDescriptor (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.handleKey (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.handleKeyEvent (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.handleVehicleCollidedVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.hasBonusCap (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.hotReloadCGF (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.initSpace (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.isForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.isObserver (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.isPlayerInSquad (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.isSynchronized (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleMoving (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.isVehiclesColorized (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.killEngine (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.leaveArena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.loadPrerequisites (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.logBattleLoadingFinished (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.logXMPPEvents (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.makeDefaultAvatarShotParams (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.makeDenunciation (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.makeVehicleMovementCommandByKeys (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.messenger_onActionByServer_chat2 (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.modifyPlayerRelations (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.moveVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.moveVehicleByCurrentKeys (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.muteSounds (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onAutoAimVehicleLost (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onBattleEvents (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onBecomeNonPlayer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onBecomePlayer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onCmdResponse (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onCmdResponseExt (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onCollisionWithVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onDynamicComponentCreated (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onEnterWorld (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onFrictionWithVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onIGRTypeChanged (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onKickedFromArena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onKickedFromServer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onLeaveWorld (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onLockTarget (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onLoginToCellFailed (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onObservedByEnemy (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onPrereqsLoaded (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onRandomEvent (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onRankUpdated (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onRepairPointAction (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onRoundFinished (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerEnemySpotted (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerInSectorChanged (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onSightPointerVehicleDetected (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onSpaceLoaded (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onStreamComplete (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onSwitchViewpoint (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onTokenReceived (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onUnitCallOk (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onUnitError (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.onVehicleChanged (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.physicModeChanged (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.playSoundIfNotMuted (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.predictVehicleSetting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.prerequisites (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.processInvitations (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.projectileMover (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.receiveAccountStats (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.receiveBattleResults (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.receiveEmptyBattleResults (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.receiveNotification (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.receivePhysicsDebugInfo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.redrawVehicleOnRespawn (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.reload (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.reloadPlans (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.replenishAmmo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.requestAccountStats (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.requestToken (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.resetVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.selectPlayer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.setClientReady (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.setComponentsVisibility (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.setForcedGuiControlMode (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.setIsObserver (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.setPlayerReadyToBattle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.setProjectilesPause (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.setUpdatedGoodiesSnapshot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.setVehicleOverturned (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.set_isGunLocked (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.set_observableTeamID (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleAuxPhysicsData (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleGear (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.set_ownVehicleHullAimingPitchPacked (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.set_playerVehicleID (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.shoot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.shootDualGun (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.showDevelopmentInfo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.showOtherVehicleDamagedDevices (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.showOwnVehicleHitDirection (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.showShotResults (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.showTracer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.showVehicleDamageInfo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.showVehicleError (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.startResurrecting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.startWaitingForShot (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.stopSetupSelection (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.stopTracer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.storeClientCtx (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.syncVehicleAttrs (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.targetBlur (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.targetFocus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.teleportVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.tuneupVehicle (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.tuneupVehiclePhysics (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.update (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateArena (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateAvatarPrivateStats (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateBurnoutUnavailable (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateBurnoutWarning (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateCarriedFlagPositions (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateDeathZoneWarningNotification (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateDestroyedDevicesIsRepairing (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateDrownLevel (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateDualGunState (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateDualGunStatus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateGunMarker (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateIsOtherVehicleDamagedDevicesVisible (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateMultiGunCollisions (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateOverturnLevel (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updatePersonalDeathZoneWarningNotification (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateQuestProgress (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateResourceAmount (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateSiegeStateStatus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateTargetVehicleID (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateTargetingInfo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleAmmo (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleAmmoStates (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleClipReloadTime (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleDeathZoneTimer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleDestroyTimer (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleGunReloadTime (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleHealth (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleOptionalDeviceStatus (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleSetting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.updateVehicleSettings (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.userSeesWorld (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.vehicle_onAppearanceReady (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.vehicle_onLeaveWorld (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.verifyShooting (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_METHOD → gui.mods.mod_m_auto_repair.PlayerAvatar.waitForPlayerChoice (Runtime class dictionary)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.aimingInfo (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.autoAimVehicle (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.canMakeDualShot (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.consistentMatrices (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.deviceStates (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.fireInVehicle (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.followTeamID (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.inCharge (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.initCompleted (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.isDisableRespawnMode (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.isOnArena (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.isOwnBarrelUnderWater (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.isSimulationSceneActive (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleAlive (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleDrowning (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.isVehicleOverturned (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.isWaitingForShot (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.magneticAutoAimTags (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.target (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — DECLARES_PROPERTY → gui.mods.mod_m_auto_repair.PlayerAvatar.vehicles (Runtime property descriptor)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → BigWorld.Entity (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → ClientChat.ClientChat (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.AvatarObserver.AvatarObserver (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.CombatEquipmentManager.CombatEquipmentManager (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.avatar_epic_data.AvatarEpicData (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.avatar_postmortem_component.AvatarPostmortemComponent (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.avatar_recovery_mechanic.AvatarRecoveryMechanic (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.team_healthbar_mechanic.TeamHealthbarMechanic (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.triggers_controller.TriggersController (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.vehicle_removal_controller.VehicleRemovalController (Runtime class __bases__)
- gui.mods.mod_m_auto_repair.PlayerAvatar — INHERITS → avatar_components.visual_script_controller.VisualScriptController (Runtime class __bases__)
- gui.mods.mod_m_auto_repair — EXPOSES_RUNTIME_INSTANCE → gui.mods.mod_m_auto_repair.AutoTrackRepair (Instance found in module global namespace)
- gui.mods.mod_m_auto_repair — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.mods.mod_m_auto_repair — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:29Z | runtime_introspection | Read-only REPL inventory: 336 symbols and 343 relationships.
