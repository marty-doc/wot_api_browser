# gui.game_control.special_sound_ctrl runtime API

- Module: gui.game_control.special_sound_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:10Z
- Symbols: 208
- Resources: 0

## Runtime symbols

### gui.game_control.special_sound_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "AltVoicesSetting", 
    "CREW_GENDER_SWITCHES", 
    "CURRENT_REALM", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "ISettingsCore", 
    "ISpecialSoundCtrl", 
    "ITEM_DEFS_PATH", 
    "NO_CREW_SKIN_ID", 
    "NO_CREW_SKIN_SOUND_SET", 
    "Outfit", 
    "ResMgr", 
    "SPECIAL_VOICE_TAG", 
    "SoundGroups", 
    "SpecialSoundCtrl", 
    "VehicleDescr", 
    "_FULL_CREW_CONDITION", 
    "_VoiceoverParams", 
    "_XML_PATH", 
    "_genderStrToSwitch", 
    "_isFullCrewCheckers", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "g_playerEvents", 
    "isDarjeelingCrewCompleted", 
    "isErwinCrewCompleted", 
    "isHW25CrewCNCompleted", 
    "isHW25CrewCompleted", 
    "isMihoCrewCompleted", 
    "isMikaCrewCompleted", 
    "isNakajimaCrewCompleted", 
    "isWitchesCrewCompleted", 
    "isYhaCrewCompleted", 
    "logging", 
    "namedtuple", 
    "nations", 
    "settings_constants", 
    "tankmen", 
    "viewitems"
  ]
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ALT_VOICES_PREVIEW", 
    "DEFAULT_IDX", 
    "PREVIEW_SOUNDS_COUNT", 
    "SOUND_MODE_TYPE", 
    "_AltVoicesSetting__applyNationalMode", 
    "_AltVoicesSetting__applyRegularMode", 
    "_AltVoicesSetting__getSoundModeType", 
    "_AltVoicesSetting__getSoundModesList", 
    "_AltVoicesSetting__specialSounds", 
    "_get", 
    "_getOptions", 
    "_set", 
    "app", 
    "clearPreviewSound", 
    "fini", 
    "getDefaultValue", 
    "getSystemModeType", 
    "isOptionEnabled", 
    "isSoundModeValid", 
    "playPreview", 
    "playPreviewSound", 
    "preview", 
    "revert", 
    "setSystemValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.StorageDumpSetting"
  ]
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting._AltVoicesSetting__applyNationalMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting._AltVoicesSetting__applyRegularMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting._AltVoicesSetting__getSoundModeType

- Kind: method
- Signature: (self, soundMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting._AltVoicesSetting__getSoundModesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting._get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting._getOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting._set

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting.clearPreviewSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting.getDefaultValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting.getSystemModeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting.isOptionEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting.isSoundModeValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting.playPreview

- Kind: method
- Signature: (self, sound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting.playPreviewSound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting.preview

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.AltVoicesSetting.setSystemValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.AltVoicesSetting"
}

### gui.game_control.special_sound_ctrl.CREW_GENDER_SWITCHES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT", 
    "FEMALE", 
    "GENDER_ALL", 
    "GROUP", 
    "MALE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.special_sound_ctrl.CURRENT_REALM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider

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

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.IBattleSessionProvider"
}

### gui.game_control.special_sound_ctrl.ILobbyContext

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

### gui.game_control.special_sound_ctrl.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ILobbyContext"
}

### gui.game_control.special_sound_ctrl.ISettingsCore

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

### gui.game_control.special_sound_ctrl.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISettingsCore"
}

### gui.game_control.special_sound_ctrl.ISpecialSoundCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.arenaMusicSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ISpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.checkTagForSpecialVoice

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.setPlayerVehicle

- Kind: method
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.ISpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.specialVoice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.ISpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.ITEM_DEFS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.special_sound_ctrl.NO_CREW_SKIN_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.special_sound_ctrl.NO_CREW_SKIN_SOUND_SET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.special_sound_ctrl.Outfit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "_Outfit__getTypeRegions", 
    "_Outfit__itemsCounter", 
    "_Outfit__styleProgressionLevel", 
    "_Outfit__styleSerialNumber", 
    "_construct", 
    "_containers", 
    "_id", 
    "_originalCDT", 
    "_styleDescr", 
    "_validateVehicle", 
    "_vehicleCD", 
    "adjust", 
    "chassis", 
    "clear", 
    "containers", 
    "copy", 
    "customizationDisplayType", 
    "diff", 
    "discard", 
    "getContainer", 
    "gun", 
    "has", 
    "hull", 
    "id", 
    "invalidate", 
    "invalidateItemsCounter", 
    "isEmpty", 
    "isEqual", 
    "items", 
    "itemsCounter", 
    "itemsFull", 
    "misc", 
    "modelsSet", 
    "originalCustomizationDisplayType", 
    "pack", 
    "patch", 
    "progressionLevel", 
    "removePreview", 
    "removeStyle", 
    "serialNumber", 
    "setContainer", 
    "setProgressionLevel", 
    "setSerialNumber", 
    "slots", 
    "slotsData", 
    "style", 
    "turret", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.HasStrCD"
  ]
}

### gui.game_control.special_sound_ctrl.Outfit._Outfit__getTypeRegions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit._construct

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit._validateVehicle

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.containers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.customizationDisplayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.getContainer

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.has

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.invalidateItemsCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.isEqual

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.itemsCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.itemsFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.misc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.originalCustomizationDisplayType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.patch

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.progressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.removePreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.removeStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.serialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.setContainer

- Kind: method
- Signature: (self, areaID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.setProgressionLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.setSerialNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.slots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.slotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.style

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.Outfit.vehicleCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.Outfit"
}

### gui.game_control.special_sound_ctrl.SPECIAL_VOICE_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "ALICE", 
    "ALL", 
    "BATTLE_OF_BLOGGERS", 
    "BATTLE_OF_BLOGGERS_2021", 
    "BPH_2022", 
    "BP_12_M", 
    "BP_13", 
    "BP_14_M", 
    "BP_15_M", 
    "BP_16_M", 
    "BP_17_DC_M", 
    "BP_18_M", 
    "BP_18_NM", 
    "BP_19_M", 
    "BP_20_M", 
    "BP_21_M", 
    "BP_21_NM", 
    "BP_H2", 
    "BP_H4", 
    "BP_H5", 
    "BP_H6", 
    "BUFFON", 
    "CELEBRITY_2021", 
    "CELEBRITY_2022", 
    "CELEBRITY_2023", 
    "CELEBRITY_2024", 
    "CELEBRITY_2025", 
    "CELEBRITY_2026", 
    "CELEBRITY_2027", 
    "CTM_24", 
    "CYGAN", 
    "DARJEELING", 
    "DAY_OF_COSMONAUTICS_21", 
    "EDELWEISS", 
    "ERIKA", 
    "ERWIN", 
    "FR_SPARK", 
    "G_I_JOE_2022", 
    "G_I_JOE_TWITCH_2021", 
    "HAND_OF_BLOOD", 
    "HW25_DA_KUN_CN", 
    "HW25_LU_JUN_CN", 
    "HW25_MAILAND", 
    "HW25_MOUZ_AKROBAT", 
    "HW25_PANCHEZHANG_CN", 
    "HW25_QUICKYBABY", 
    "HW25_SKILL4LTU", 
    "HW25_TITI_CN", 
    "JAGER_MAILAND", 
    "JAGER_MOUZAKROBAT", 
    "KEI", 
    "MARTY_VOLE", 
    "MIHO", 
    "MIKA", 
    "MT_LB_1", 
    "MT_LB_4", 
    "NAKAJIMA", 
    "NAMELESS", 
    "OFFSPRING", 
    "QUICKY_BABY", 
    "RACER", 
    "RACER_EN", 
    "SABATON", 
    "SABATON_2021", 
    "SKILL_4_LTU", 
    "TALKTOME_GOOSE", 
    "WHITE_TIGER_EVENT_2021", 
    "WHITE_TIGER_EVENT_2022", 
    "WHITE_TIGER_EVENT_2023", 
    "WHITE_TIGER_EVENT_2024", 
    "WITCHES_CREW", 
    "YHA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_SpecialSoundCtrl__getSpecialModeForCrew", 
    "_SpecialSoundCtrl__lobbyContext", 
    "_SpecialSoundCtrl__onAvatarBecomeNonPlayer", 
    "_SpecialSoundCtrl__readSpecialVoices", 
    "_SpecialSoundCtrl__sessionProvider", 
    "_SpecialSoundCtrl__setArenaMusicByStyle", 
    "_SpecialSoundCtrl__setSpecialVoice", 
    "_SpecialSoundCtrl__setSpecialVoiceByCommanderSkinID", 
    "_SpecialSoundCtrl__setSpecialVoiceByTankmen", 
    "_SpecialSoundCtrl__setSpecialVoiceByVehicle", 
    "_SpecialSoundCtrl__setVoiceoverByVehicleOrTankman", 
    "_SpecialSoundCtrl__settingsCore", 
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "fini", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "init", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISpecialSoundCtrl"
  ]
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__getSpecialModeForCrew

- Kind: method
- Signature: (self, tag, vehicleType, crewGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__onAvatarBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__readSpecialVoices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setArenaMusicByStyle

- Kind: method
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setSpecialVoice

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setSpecialVoiceByCommanderSkinID

- Kind: method
- Signature: (self, isFemale, commanderSkinID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setSpecialVoiceByTankmen

- Kind: method
- Signature: (self, vehicleType, crewGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setSpecialVoiceByVehicle

- Kind: method
- Signature: (self, vehicleName, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setVoiceoverByVehicleOrTankman

- Kind: method
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl.arenaMusicSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl.checkTagForSpecialVoice

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl.setPlayerVehicle

- Kind: method
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.SpecialSoundCtrl.specialVoice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl.SpecialSoundCtrl"
}

### gui.game_control.special_sound_ctrl.VehicleDescr

- Kind: function
- Signature: (compactDescr=, typeID=, typeName=, xmlPath=, extData=, forceUpdateAttrs=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.special_sound_ctrl._FULL_CREW_CONDITION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.special_sound_ctrl._VoiceoverParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_VoiceoverParams(languageMode, genderSwitch, onlyInNational)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "genderSwitch", 
    "languageMode", 
    "onlyInNational"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.special_sound_ctrl._VoiceoverParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl._VoiceoverParams"
}

### gui.game_control.special_sound_ctrl._VoiceoverParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _VoiceoverParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl._VoiceoverParams"
}

### gui.game_control.special_sound_ctrl._VoiceoverParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _VoiceoverParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.special_sound_ctrl._VoiceoverParams"
}

### gui.game_control.special_sound_ctrl._VoiceoverParams.genderSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl._VoiceoverParams"
}

### gui.game_control.special_sound_ctrl._VoiceoverParams.languageMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl._VoiceoverParams"
}

### gui.game_control.special_sound_ctrl._VoiceoverParams.onlyInNational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.special_sound_ctrl._VoiceoverParams"
}

### gui.game_control.special_sound_ctrl._XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.special_sound_ctrl._logger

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

### gui.game_control.special_sound_ctrl.g_playerEvents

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

### gui.game_control.special_sound_ctrl.isDarjeelingCrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.special_sound_ctrl.isErwinCrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.special_sound_ctrl.isHW25CrewCNCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.special_sound_ctrl.isHW25CrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.special_sound_ctrl.isMihoCrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.special_sound_ctrl.isMikaCrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.special_sound_ctrl.isNakajimaCrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.special_sound_ctrl.isWitchesCrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.special_sound_ctrl.isYhaCrewCompleted

- Kind: function
- Signature: (vehicleType, tankmenGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.special_sound_ctrl.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.special_sound_ctrl.viewitems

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

- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting._AltVoicesSetting__applyNationalMode (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting._AltVoicesSetting__applyRegularMode (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting._AltVoicesSetting__getSoundModeType (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting._AltVoicesSetting__getSoundModesList (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting._get (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting._getOptions (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting._set (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting.clearPreviewSound (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting.fini (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting.getDefaultValue (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting.getSystemModeType (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting.isOptionEnabled (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting.isSoundModeValid (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting.playPreview (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting.playPreviewSound (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting.preview (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting.revert (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_METHOD → gui.game_control.special_sound_ctrl.AltVoicesSetting.setSystemValue (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.AltVoicesSetting.app (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.AltVoicesSetting — INHERITS → account_helpers.settings_core.options.StorageDumpSetting (Runtime class __bases__)
- gui.game_control.special_sound_ctrl.CREW_GENDER_SWITCHES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.special_sound_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ILobbyContext — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.special_sound_ctrl.ISpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.ISpecialSoundCtrl — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit._construct (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit._validateVehicle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.adjust (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.clear (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.containers (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.copy (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.customizationDisplayType (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.diff (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.discard (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.getContainer (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.has (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.invalidate (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.invalidateItemsCounter (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.isEmpty (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.isEqual (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.items (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.itemsFull (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.pack (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.patch (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.removePreview (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.removeStyle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.setContainer (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.setProgressionLevel (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.setSerialNumber (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.slots (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_METHOD → gui.game_control.special_sound_ctrl.Outfit.slotsData (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.Outfit.chassis (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.Outfit.gun (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.Outfit.hull (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.Outfit.id (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.Outfit.itemsCounter (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.Outfit.misc (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.Outfit.modelsSet (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.Outfit.progressionLevel (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.Outfit.serialNumber (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.Outfit.style (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.Outfit.turret (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.Outfit.vehicleCD (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.Outfit — INHERITS → gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- gui.game_control.special_sound_ctrl.SPECIAL_VOICE_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__getSpecialModeForCrew (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__onAvatarBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__readSpecialVoices (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setArenaMusicByStyle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setSpecialVoice (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setSpecialVoiceByCommanderSkinID (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setSpecialVoiceByTankmen (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setSpecialVoiceByVehicle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.SpecialSoundCtrl._SpecialSoundCtrl__setVoiceoverByVehicleOrTankman (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.SpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.SpecialSoundCtrl.fini (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.SpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.SpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.SpecialSoundCtrl.init (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_METHOD → gui.game_control.special_sound_ctrl.SpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.SpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl.SpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.game_control.special_sound_ctrl.SpecialSoundCtrl — INHERITS → skeletons.gui.game_control.ISpecialSoundCtrl (Runtime class __bases__)
- gui.game_control.special_sound_ctrl._VoiceoverParams — DECLARES_METHOD → gui.game_control.special_sound_ctrl._VoiceoverParams._asdict (Runtime class dictionary)
- gui.game_control.special_sound_ctrl._VoiceoverParams — DECLARES_METHOD → gui.game_control.special_sound_ctrl._VoiceoverParams._make (Runtime class dictionary)
- gui.game_control.special_sound_ctrl._VoiceoverParams — DECLARES_METHOD → gui.game_control.special_sound_ctrl._VoiceoverParams._replace (Runtime class dictionary)
- gui.game_control.special_sound_ctrl._VoiceoverParams — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl._VoiceoverParams.genderSwitch (Runtime property descriptor)
- gui.game_control.special_sound_ctrl._VoiceoverParams — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl._VoiceoverParams.languageMode (Runtime property descriptor)
- gui.game_control.special_sound_ctrl._VoiceoverParams — DECLARES_PROPERTY → gui.game_control.special_sound_ctrl._VoiceoverParams.onlyInNational (Runtime property descriptor)
- gui.game_control.special_sound_ctrl._VoiceoverParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.special_sound_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.special_sound_ctrl — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.special_sound_ctrl — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.game_control.special_sound_ctrl — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.game_control.special_sound_ctrl — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.game_control.special_sound_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.game_control.special_sound_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.special_sound_ctrl — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.game_control.special_sound_ctrl — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.special_sound_ctrl — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:54Z | runtime_introspection | Read-only REPL inventory: 208 symbols and 197 relationships.
