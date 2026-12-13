# gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders runtime API

- Module: gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:44Z
- Symbols: 140
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AutoReloadParamsExtender", 
    "AutoShootParamsExtender", 
    "CONTINUOUS_SHOTS_PER_MINUTE", 
    "DualGunParamsExtender", 
    "GUI_ITEM_TYPE", 
    "ModuleParamsExtender", 
    "ROCKET_ACCELERATION_ENGINE_POWER", 
    "ReplaceModuleParamsExtender", 
    "RocketAccelerationParamsExtender", 
    "ServerSettingsManager", 
    "TURBOSHAFT_ENGINE_POWER", 
    "TurboshaftParamsExtender", 
    "UI_STORAGE_KEYS", 
    "VehicleEngine", 
    "VehicleGun", 
    "VehicleMechanicKeys", 
    "_ModuleParamExtendInfo", 
    "absolute_import", 
    "fittingSelectModuleExtenders", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "check", 
    "highlightCheck"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender.check

- Kind: method
- Signature: (self, vehicleModule, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender.highlightCheck

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "check", 
    "highlightCheck"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender.check

- Kind: method
- Signature: (self, vehicleModule, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender.highlightCheck

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.CONTINUOUS_SHOTS_PER_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "check", 
    "highlightCheck"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender.check

- Kind: method
- Signature: (self, vehicleModule, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender.highlightCheck

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ModuleParamsExtender__settingsKey", 
    "_ModuleParamsExtender__settingsUpdated", 
    "check", 
    "extendParamList", 
    "highlightCheck", 
    "updatedHighlightSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender.check

- Kind: method
- Signature: (self, vehicleModule, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender.extendParamList

- Kind: method
- Signature: (self, paramList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender.highlightCheck

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender.updatedHighlightSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ROCKET_ACCELERATION_ENGINE_POWER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ReplaceModuleParamsExtender__replaceInfo", 
    "extendParamList"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender.extendParamList

- Kind: method
- Signature: (self, paramList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "check", 
    "extendParamList", 
    "highlightCheck"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender.check

- Kind: method
- Signature: (self, vehicleModule, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender.extendParamList

- Kind: method
- Signature: (self, paramList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender.highlightCheck

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 104, 
  "attribute_names": [
    "AIM_MAPPING", 
    "BATTLE_BORDER_MAP", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_PASS", 
    "CONTACTS", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "GAME", 
    "GRAPHICS", 
    "Offset", 
    "QUESTS_PROGRESS", 
    "SCORE_PANEL", 
    "SECTIONS", 
    "SENIORITY_AWARDS", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SOUND", 
    "Section", 
    "_MAX_AUTO_RELOAD_HIGHLIGHTS_COUNT", 
    "_MAX_AUTO_SHOOT_HIGHLIGHTS_COUNT", 
    "_MAX_DUAL_ACCURACY_HIGHLIGHTS_COUNT", 
    "_MAX_DUAL_GUN_HIGHLIGHTS_COUNT", 
    "_MAX_ROCKET_ACCELERATION_HIGHLIGHTS_COUNT", 
    "_MAX_TURBOSHAFT_HIGHLIGHTS_COUNT", 
    "_MAX_TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "_ServerSettingsManager__checkUIHighlights", 
    "_buildAimSettings", 
    "_buildMarkersSettings", 
    "_buildSectionSettings", 
    "_extractValue", 
    "_hasKeyInSection", 
    "_mapValues", 
    "_setSettingsSections", 
    "_updateToVersion", 
    "applySettings", 
    "checkAutoReloadHighlights", 
    "checkAutoShootHighlights", 
    "checkDualAccuracyHighlights", 
    "checkDualGunHighlights", 
    "checkRocketAccelerationHighlights", 
    "checkTurboshaftHighlights", 
    "checkTwinGunHighlights", 
    "getAdvancedAchievementsEarningTimestamp", 
    "getAimSetting", 
    "getBPStorage", 
    "getBattleMattersQuestProgress", 
    "getBattleMattersQuestWasShowed", 
    "getDisableAnimTooltipFlag", 
    "getLastFullCompletedPM3OperationID", 
    "getLimitedUIProgress", 
    "getMarkersSetting", 
    "getNewYearStorage", 
    "getOnceOnlyHintsSetting", 
    "getOnceOnlyHintsSettings", 
    "getPM3InstalledVehDetails", 
    "getPM4InstalledVehDetails", 
    "getPersonalMission3Data", 
    "getPersonalMission4Data", 
    "getSection", 
    "getSectionSettings", 
    "getSections", 
    "getSessionStatsSettings", 
    "getSetting", 
    "getUIStorage", 
    "getUIStorage2", 
    "getVersion", 
    "getViewedReferralProgramSeason", 
    "isLimitedUICompleted", 
    "saveInBPStorage", 
    "saveInNewYearStorage", 
    "saveInUIStorage", 
    "saveInUIStorage2", 
    "setAdvancedAchievementsEarningTimestamp", 
    "setAimSettings", 
    "setBattleMattersQuestProgress", 
    "setBattleMattersQuestWasShowed", 
    "setDisableAnimTooltipFlag", 
    "setHintTutorialState", 
    "setLimitedUICompleted", 
    "setLimitedUIGroupProgress", 
    "setMarkersSettings", 
    "setOnceOnlyHintsSettings", 
    "setPM3VehDetailInstalled", 
    "setPM4OperationFirstEntrance", 
    "setPM4VehDetailInstalled", 
    "setPersonalMission3Data", 
    "setPersonalMission4Data", 
    "setQuestProgressSettings", 
    "setSectionSettings", 
    "setSections", 
    "setSessionStatsSettings", 
    "setSettings", 
    "setViewedReferralProgramSeason", 
    "settingsCache", 
    "updateBPStorageData", 
    "updateIsHintTutorial", 
    "updateUIStorageCounter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._ServerSettingsManager__checkUIHighlights

- Kind: method
- Signature: (self, key, maxVal, increase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._buildAimSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._buildMarkersSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._buildSectionSettings

- Kind: method
- Signature: (self, section, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._extractValue

- Kind: method
- Signature: (self, key, storedValue, default, masks, offsets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._hasKeyInSection

- Kind: method
- Signature: (self, section, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._mapValues

- Kind: method
- Signature: (self, settings, storingValue, masks, offsets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._setSettingsSections

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._updateToVersion

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.applySettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkAutoReloadHighlights

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkAutoShootHighlights

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkDualAccuracyHighlights

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkDualGunHighlights

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkRocketAccelerationHighlights

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkTurboshaftHighlights

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkTwinGunHighlights

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getAdvancedAchievementsEarningTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getAimSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getBPStorage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getBattleMattersQuestProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getBattleMattersQuestWasShowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getDisableAnimTooltipFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getLastFullCompletedPM3OperationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getLimitedUIProgress

- Kind: method
- Signature: (self, storageIdx, offset, ruleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getMarkersSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getNewYearStorage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getOnceOnlyHintsSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getOnceOnlyHintsSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getPM3InstalledVehDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getPM4InstalledVehDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getPersonalMission3Data

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getPersonalMission4Data

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSectionSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSessionStatsSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getUIStorage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getUIStorage2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getVersion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getViewedReferralProgramSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.isLimitedUICompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.saveInBPStorage

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.saveInNewYearStorage

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.saveInUIStorage

- Kind: method
- Signature: (self, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.saveInUIStorage2

- Kind: method
- Signature: (self, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setAdvancedAchievementsEarningTimestamp

- Kind: method
- Signature: (self, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setAimSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setBattleMattersQuestProgress

- Kind: method
- Signature: (self, lastSeenProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setBattleMattersQuestWasShowed

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setDisableAnimTooltipFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setHintTutorialState

- Kind: method
- Signature: (self, hint, hintSeen, tutorialSeen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setLimitedUICompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setLimitedUIGroupProgress

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setMarkersSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setOnceOnlyHintsSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPM3VehDetailInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPM4OperationFirstEntrance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPM4VehDetailInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPersonalMission3Data

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPersonalMission4Data

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setQuestProgressSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setSectionSettings

- Kind: method
- Signature: (self, section, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setSections

- Kind: method
- Signature: (self, sections, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setSessionStatsSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setViewedReferralProgramSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.updateBPStorageData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.updateIsHintTutorial

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.updateUIStorageCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TURBOSHAFT_ENGINE_POWER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "check", 
    "extendParamList", 
    "highlightCheck"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender.check

- Kind: method
- Signature: (self, vehicleModule, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender.extendParamList

- Kind: method
- Signature: (self, paramList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender.highlightCheck

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.UI_STORAGE_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACHIEVEMENT_EDIT_VIEW_VISITED", 
    "AUTO_RELOAD_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOOT_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOT_NPD_SHELLS_MARK_IS_SHOWN", 
    "C11N_VEHICLE_LIST_HINT_ACTION_TAKEN", 
    "DISABLE_ANIMATED_TOOLTIP", 
    "DUAL_ACCURACY_HIGHLIGHTS_COUNTER", 
    "DUAL_GUN_HIGHLIGHTS_COUNTER", 
    "FIELD_POST_HINT_IS_SHOWN", 
    "IS_CONFIRM_EMAIL_OVERLAY_ALLOWED", 
    "LIMITED_UI_ALL_NOVICE_RULES_COMPLETED", 
    "MUTABLE_DAMAGE_SHELL_MARK_IS_SHOWN", 
    "NEW_C11N_SECTION_HINT_ACTION_TAKEN", 
    "ONE_TIME_GIFT_INTRO_SHOWN", 
    "OPTIONAL_DEVICE_SETUP_INTRO_SHOWN", 
    "POST_PROGRESSION_INTRO_SHOWN", 
    "REFERRAL_BUTTON_CIRCLES_SHOWN", 
    "ROCKET_ACCELERATION_HIGHLIGHTS_COUNTER", 
    "STEAM_ADD_EMAIL_OVERLAY_SHOWN", 
    "TURBOSHAFT_HIGHLIGHTS_COUNTER", 
    "TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "VEHICLE_C11N_FILTER_HINT_ACTION_TAKEN", 
    "VEH_PREVIEW_POST_PROGRESSION_BULLET_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "getConflictedEquipments", 
    "getInstalledVehicles", 
    "hasMechanic", 
    "iconName", 
    "isInstalled"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.getConflictedEquipments

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.hasMechanic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.iconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "_defaultAmmo", 
    "_getDefaultAmmo", 
    "_getMaxAmmo", 
    "_getShortInfoKey", 
    "_maxAmmo", 
    "defaultAmmo", 
    "getDescriptor", 
    "getGUIEmblemID", 
    "getInstalledVehicles", 
    "getReloadingType", 
    "hasMechanic", 
    "iconName", 
    "isAutoReloadable", 
    "isAutoReloadableWithBoost", 
    "isAutoShoot", 
    "isClipGun", 
    "isDamageMutable", 
    "isDualGun", 
    "isInstalled", 
    "isLowChargeShotGun", 
    "isNonPiercingDamage", 
    "isTwinGun", 
    "maxAmmo", 
    "mayInstall", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun._getDefaultAmmo

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun._getMaxAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun._getShortInfoKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.defaultAmmo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.getDescriptor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.getReloadingType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.hasMechanic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.iconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isAutoReloadable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isAutoReloadableWithBoost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isAutoShoot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isClipGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isDamageMutable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isDualGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isLowChargeShotGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isNonPiercingDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isTwinGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.maxAmmo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleMechanicKeys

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

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ModuleParamsExtenderData(param, replaceParam)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "param", 
    "replaceParam"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ModuleParamsExtenderData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ModuleParamsExtenderData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo.param

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo.replaceParam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo"
}

### gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.fittingSelectModuleExtenders

- Kind: function
- Signature: ()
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

- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender.highlightCheck (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoReloadParamsExtender — INHERITS → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender.highlightCheck (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.AutoShootParamsExtender — INHERITS → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender.highlightCheck (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.DualGunParamsExtender — INHERITS → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender.extendParamList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender.highlightCheck (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender.updatedHighlightSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender.extendParamList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ReplaceModuleParamsExtender — INHERITS → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender.extendParamList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender.highlightCheck (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.RocketAccelerationParamsExtender — INHERITS → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._ServerSettingsManager__checkUIHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._buildAimSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._buildMarkersSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._buildSectionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._extractValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._hasKeyInSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._mapValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._setSettingsSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager._updateToVersion (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkAutoReloadHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkAutoShootHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkDualAccuracyHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkDualGunHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkRocketAccelerationHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkTurboshaftHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.checkTwinGunHighlights (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getAdvancedAchievementsEarningTimestamp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getAimSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getBPStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getBattleMattersQuestProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getBattleMattersQuestWasShowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getDisableAnimTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getLastFullCompletedPM3OperationID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getLimitedUIProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getMarkersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getNewYearStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getOnceOnlyHintsSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getOnceOnlyHintsSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getPM3InstalledVehDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getPM4InstalledVehDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getPersonalMission3Data (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getPersonalMission4Data (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSectionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSessionStatsSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getUIStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getUIStorage2 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getVersion (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.getViewedReferralProgramSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.isLimitedUICompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.saveInBPStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.saveInNewYearStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.saveInUIStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.saveInUIStorage2 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setAdvancedAchievementsEarningTimestamp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setAimSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setBattleMattersQuestProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setBattleMattersQuestWasShowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setDisableAnimTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setHintTutorialState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setLimitedUICompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setLimitedUIGroupProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setMarkersSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setOnceOnlyHintsSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPM3VehDetailInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPM4OperationFirstEntrance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPM4VehDetailInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPersonalMission3Data (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setPersonalMission4Data (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setQuestProgressSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setSectionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setSessionStatsSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.setViewedReferralProgramSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.updateBPStorageData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.updateIsHintTutorial (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager.updateUIStorageCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ServerSettingsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender.extendParamList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender.highlightCheck (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.TurboshaftParamsExtender — INHERITS → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.ModuleParamsExtender (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.UI_STORAGE_KEYS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.getConflictedEquipments (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.getInstalledVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.hasMechanic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.isInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine.iconName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleEngine — INHERITS → gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun._getDefaultAmmo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun._getMaxAmmo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun._getShortInfoKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.getInstalledVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.getReloadingType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.hasMechanic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isAutoReloadable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isAutoReloadableWithBoost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isAutoShoot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isClipGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isDamageMutable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isDualGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isLowChargeShotGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isNonPiercingDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.isTwinGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.mayInstall (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.defaultAmmo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.iconName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.maxAmmo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun.userType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleGun — INHERITS → gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo.param (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo.replaceParam (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders._ModuleParamExtendInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.fitting_select.module_extenders — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:44Z | runtime_introspection | Read-only REPL inventory: 140 symbols and 136 relationships.
