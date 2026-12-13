# grinch.gui.battle_control.controllers.repository runtime API

- Module: grinch.gui.battle_control.controllers.repository
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:31Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### grinch.gui.battle_control.controllers.repository

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "ArmorFlashlightBattleController", 
    "AutoShootControllerFactory", 
    "ControllersRepositoryByBonuses", 
    "EventAppearanceCacheController", 
    "GrinchBattleControllerRepository", 
    "GrinchIngameHelpController", 
    "GrinchSharedControllerRepository", 
    "GrinchSoundBattleController", 
    "OverrideSettingsController", 
    "SharedControllersRepository", 
    "absolute_import", 
    "aiming_sounds_ctrl", 
    "anonymizer_fakes_ctrl", 
    "arena_border_ctrl", 
    "arena_load_ctrl", 
    "avatar_stats_ctrl", 
    "battle_field_ctrl", 
    "battle_hints_ctrl", 
    "battle_spam_ctrl", 
    "callout_ctrl", 
    "chat_cmd_ctrl", 
    "consumables", 
    "deathzones_ctrl", 
    "debug_ctrl", 
    "default_maps_ctrl", 
    "drr_scale_ctrl", 
    "feedback_adaptor", 
    "game_messages_ctrl", 
    "game_restrictions_msgs_ctrl", 
    "hit_direction_ctrl", 
    "kill_cam_ctrl", 
    "map_zones_ctrl", 
    "period_ctrl", 
    "perk_ctrl", 
    "personal_efficiency_ctrl", 
    "prebattle_setups_ctrl", 
    "quest_progress_ctrl", 
    "spectator_ctrl", 
    "spotting_indicators_ctrl", 
    "team_bases_ctrl", 
    "typing", 
    "vehicle_state_ctrl", 
    "view_points_ctrl"
  ]
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_ArmorFlashlightBattleController__updateArmorFlashlightSingletonVisibility", 
    "_hide", 
    "_onArenaVehicleKilled", 
    "_onCrosshairViewChanged", 
    "_onSettingsChanged", 
    "_resolveTargetTank", 
    "_setSettings", 
    "_setShootingParams", 
    "_startFlashlight", 
    "_stopFlashlight", 
    "_subscribeToBattleSessionEvents", 
    "_unsubscribeFromBattleSessionEvents", 
    "_updateVisibilityState", 
    "addHideReason", 
    "clientMarkerDataProvider", 
    "getControllerID", 
    "gunMarkersFlags", 
    "removeHideReason", 
    "serverMarkerDataProvider", 
    "sessionProvider", 
    "settingsCore", 
    "spaceLoadCompleted", 
    "stopControl", 
    "toggle", 
    "zoomFactor"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.armor_flashlight.interfaces.IArmorFlashlightBattleController"
  ]
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._ArmorFlashlightBattleController__updateArmorFlashlightSingletonVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._onArenaVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._resolveTargetTank

- Kind: method
- Signature: (self, appearing)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._setSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._setShootingParams

- Kind: method
- Signature: (self, hitPoint, direction, gunAimingCircleSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._startFlashlight

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._stopFlashlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._subscribeToBattleSessionEvents

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._unsubscribeFromBattleSessionEvents

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._updateVisibilityState

- Kind: method
- Signature: (self, markerType, gunMarkerState, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.addHideReason

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.removeHideReason

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.toggle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController"
}

### grinch.gui.battle_control.controllers.repository.AutoShootControllerFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_AUTO_SHOOT_CONTROLLERS_MAP", 
    "createAutoShootController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.battle_control.controllers.repository.AutoShootControllerFactory.createAutoShootController

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.AutoShootControllerFactory"
}

### grinch.gui.battle_control.controllers.repository.ControllersRepositoryByBonuses

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

### grinch.gui.battle_control.controllers.repository.ControllersRepositoryByBonuses.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.ControllersRepositoryByBonuses"
}

### grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_addListeners", 
    "_removeListeners", 
    "_updateSpawnList", 
    "collectPrerequisitesForEventBattle", 
    "startControl", 
    "stopControl", 
    "updateSpawnList"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

### grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController"
}

### grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController"
}

### grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController._updateSpawnList

- Kind: method
- Signature: (self, spawnListData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController"
}

### grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController.collectPrerequisitesForEventBattle

- Kind: method
- Signature: (typeDescriptor, outfit, spaceID, isTurretDetached, damageState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController"
}

### grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController"
}

### grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController"
}

### grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController.updateSpawnList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController"
}

### grinch.gui.battle_control.controllers.repository.GrinchBattleControllerRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

### grinch.gui.battle_control.controllers.repository.GrinchBattleControllerRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchBattleControllerRepository"
}

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_GrinchIngameHelpController__appLoader", 
    "_GrinchIngameHelpController__closeHelpWindow", 
    "_GrinchIngameHelpController__handleKeyUpEvent", 
    "_GrinchIngameHelpController__openHelpWindow", 
    "_GrinchIngameHelpController__window", 
    "canShow", 
    "getControllerID", 
    "showIngameHelp", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController._GrinchIngameHelpController__closeHelpWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController"
}

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController._GrinchIngameHelpController__handleKeyUpEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController"
}

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController._GrinchIngameHelpController__openHelpWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController"
}

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.canShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController"
}

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController"
}

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.showIngameHelp

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController"
}

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController"
}

### grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController"
}

### grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "create", 
    "getAreaMarkersController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.SharedControllersRepository"
  ]
}

### grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository"
}

### grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository.getAreaMarkersController

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository"
}

### grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getControllerID", 
    "getVehicleHitResultSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
  ]
}

### grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController"
}

### grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController.getVehicleHitResultSound

- Kind: method
- Signature: (self, enemyVehID, hitFlags, enemiesHitCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController"
}

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_OVERRIDE_SETTINGS_PATH", 
    "_OverrideSettingsController__isOverridden", 
    "_OverrideSettingsController__isSettingsReady", 
    "_OverrideSettingsController__onSettingsChanged", 
    "_OverrideSettingsController__setOverrides", 
    "_OverrideSettingsController__settingsCache", 
    "_OverrideSettingsController__settingsCore", 
    "_OverrideSettingsController__unsubscribe", 
    "_data", 
    "defaultTab", 
    "disabledTabs", 
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IOverrideSettingsController"
  ]
}

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__isSettingsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__onSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__setOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController.defaultTab

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController.disabledTabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

### grinch.gui.battle_control.controllers.repository.OverrideSettingsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.OverrideSettingsController"
}

### grinch.gui.battle_control.controllers.repository.SharedControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "create", 
    "getAreaMarkersController", 
    "getArenaBorderController", 
    "getChatCommandsController", 
    "getMessagesController", 
    "getOptionalDevicesController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

### grinch.gui.battle_control.controllers.repository.SharedControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.SharedControllersRepository"
}

### grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getAreaMarkersController

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.SharedControllersRepository"
}

### grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getArenaBorderController

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.SharedControllersRepository"
}

### grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getChatCommandsController

- Kind: method
- Signature: (cls, setup, feedback, ammo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.SharedControllersRepository"
}

### grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getMessagesController

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.SharedControllersRepository"
}

### grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getOptionalDevicesController

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.repository.SharedControllersRepository"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._ArmorFlashlightBattleController__updateArmorFlashlightSingletonVisibility (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._hide (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._onArenaVehicleKilled (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._onCrosshairViewChanged (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._onSettingsChanged (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._resolveTargetTank (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._setSettings (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._setShootingParams (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._startFlashlight (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._stopFlashlight (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._subscribeToBattleSessionEvents (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._unsubscribeFromBattleSessionEvents (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController._updateVisibilityState (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.addHideReason (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.getControllerID (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.removeHideReason (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.spaceLoadCompleted (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.stopControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController.toggle (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — INHERITS → gui.armor_flashlight.interfaces.IArmorFlashlightBattleController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.ArmorFlashlightBattleController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.AutoShootControllerFactory — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.AutoShootControllerFactory.createAutoShootController (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.AutoShootControllerFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.ControllersRepositoryByBonuses — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.ControllersRepositoryByBonuses.create (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.ControllersRepositoryByBonuses — INHERITS → gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController._addListeners (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController._removeListeners (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController._updateSpawnList (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController.collectPrerequisitesForEventBattle (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController.startControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController.stopControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController.updateSpawnList (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.EventAppearanceCacheController — INHERITS → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.GrinchBattleControllerRepository — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.GrinchBattleControllerRepository.create (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchBattleControllerRepository — INHERITS → gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController._GrinchIngameHelpController__closeHelpWindow (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController._GrinchIngameHelpController__handleKeyUpEvent (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController._GrinchIngameHelpController__openHelpWindow (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.canShow (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.getControllerID (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.showIngameHelp (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.startControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController.stopControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchIngameHelpController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository.create (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository.getAreaMarkersController (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchSharedControllerRepository — INHERITS → gui.battle_control.controllers.repositories.SharedControllersRepository (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController.getControllerID (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController.getVehicleHitResultSound (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.GrinchSoundBattleController — INHERITS → gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__isSettingsReady (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__onSettingsChanged (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__setOverrides (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.OverrideSettingsController._OverrideSettingsController__unsubscribe (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.OverrideSettingsController.getControllerID (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.OverrideSettingsController.startControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.OverrideSettingsController.stopControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController — DECLARES_PROPERTY → grinch.gui.battle_control.controllers.repository.OverrideSettingsController.defaultTab (Runtime property descriptor)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController — DECLARES_PROPERTY → grinch.gui.battle_control.controllers.repository.OverrideSettingsController.disabledTabs (Runtime property descriptor)
- grinch.gui.battle_control.controllers.repository.OverrideSettingsController — INHERITS → gui.battle_control.arena_info.interfaces.IOverrideSettingsController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository.SharedControllersRepository — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.SharedControllersRepository.create (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.SharedControllersRepository — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getAreaMarkersController (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.SharedControllersRepository — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getArenaBorderController (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.SharedControllersRepository — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getChatCommandsController (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.SharedControllersRepository — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getMessagesController (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.SharedControllersRepository — DECLARES_METHOD → grinch.gui.battle_control.controllers.repository.SharedControllersRepository.getOptionalDevicesController (Runtime class dictionary)
- grinch.gui.battle_control.controllers.repository.SharedControllersRepository — INHERITS → gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- grinch.gui.battle_control.controllers.repository — IMPORTS → grinch.gui.battle_control.controllers.callout_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.aiming_sounds_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.anonymizer_fakes_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.arena_border_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.arena_load_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.avatar_stats_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.battle_field_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.battle_hints.controller (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.chat_cmd_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.consumables (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.deathzones_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.debug_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.default_maps_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.drr_scale_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.feedback_adaptor (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.game_messages_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.game_restrictions_msgs_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.hit_direction_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.kill_cam_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.map_zones_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.period_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.perk_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.personal_efficiency_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.prebattle_setups_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.quest_progress.quest_progress_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.spam_protection.battle_spam_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.spectator_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.spotting_indicators_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.team_bases_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.vehicle_state_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → gui.battle_control.controllers.view_points_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.repository — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:56Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 99 relationships.
