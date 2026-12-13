# battle_royale.gui.game_control runtime API

- Module: battle_royale.gui.game_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:52Z
- Symbols: 131
- Resources: 0

## Runtime symbols

### battle_royale.gui.game_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BRProgressionController", 
    "BRProgressionStageHandler", 
    "SYS_MESSAGE_TYPE", 
    "SoftException", 
    "_BRTournament", 
    "_BattleRoyale", 
    "_interface", 
    "absolute_import", 
    "awards_controller", 
    "battle_royale_controller", 
    "battle_royale_tournament_controller", 
    "br_season_provider", 
    "br_vo_controller", 
    "progression_controller", 
    "registerAwardControllerHandler", 
    "registerBRGameControllers", 
    "registerBRProgressionAwardControllers", 
    "registerGameControllers"
  ]
}

### battle_royale.gui.game_control.BRProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "PREV_POINTS_ACC_SETTINGS_KEY", 
    "PROGRESSION_QUEST_PREFIX", 
    "STORAGE_SECTION_ACC_SETTINGS_KEY", 
    "_getQuestContainer", 
    "progressionToken"
  ], 
  "bases": [
    "battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests"
  ]
}

### battle_royale.gui.game_control.BRProgressionController._getQuestContainer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.BRProgressionController"
}

### battle_royale.gui.game_control.BRProgressionStageHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BRProgressionStageHandler__systemMessages", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

### battle_royale.gui.game_control.BRProgressionStageHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.BRProgressionStageHandler"
}

### battle_royale.gui.game_control.SoftException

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

### battle_royale.gui.game_control._BRTournament

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_BattleRoyaleTournamentController__clear", 
    "_BattleRoyaleTournamentController__clearInternalData", 
    "_BattleRoyaleTournamentController__doSelectRandomPrb", 
    "_BattleRoyaleTournamentController__itemsCache", 
    "_BattleRoyaleTournamentController__joinResult", 
    "_BattleRoyaleTournamentController__leaveResult", 
    "_BattleRoyaleTournamentController__lobbyContext", 
    "_BattleRoyaleTournamentController__notReadyResult", 
    "_BattleRoyaleTournamentController__onClientUpdated", 
    "_BattleRoyaleTournamentController__onCollectPrebattleInvites", 
    "_BattleRoyaleTournamentController__onPrebattleAutoInvitesChanged", 
    "_BattleRoyaleTournamentController__pushErrorSystemMessage", 
    "_BattleRoyaleTournamentController__readyResult", 
    "_BattleRoyaleTournamentController__selectRandom", 
    "_BattleRoyaleTournamentController__tournamentComponent", 
    "getParticipants", 
    "getSelectedToken", 
    "getTokens", 
    "isAvailable", 
    "isSelected", 
    "join", 
    "leave", 
    "leaveBattleRoyaleTournament", 
    "leaveCurrentAndJoinToAnotherTournament", 
    "notReady", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "ready", 
    "resetReady", 
    "selectBattleRoyaleTournament", 
    "updateParticipants"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBattleRoyaleTournamentController"
  ]
}

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__clearInternalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__doSelectRandomPrb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__joinResult

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__leaveResult

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__notReadyResult

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__onCollectPrebattleInvites

- Kind: method
- Signature: (self, autoInvites)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__onPrebattleAutoInvitesChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__pushErrorSystemMessage

- Kind: method
- Signature: (self, stringCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__readyResult

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__selectRandom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__tournamentComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.getParticipants

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.getSelectedToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.join

- Kind: method
- Signature: (self, tokenStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.leaveBattleRoyaleTournament

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.leaveCurrentAndJoinToAnotherTournament

- Kind: method
- Signature: (self, tournamentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.notReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.ready

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.resetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.selectBattleRoyaleTournament

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BRTournament.updateParticipants

- Kind: method
- Signature: (self, participants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

### battle_royale.gui.game_control._BattleRoyale

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 103, 
  "attribute_names": [
    "MAX_STORED_ARENAS_RESULTS", 
    "TOKEN_QUEST_ID", 
    "_BattleRoyaleController__analyzeClientSystem", 
    "_BattleRoyaleController__battleRoyaleTournamentController", 
    "_BattleRoyaleController__brProgression", 
    "_BattleRoyaleController__clear", 
    "_BattleRoyaleController__clearClientValues", 
    "_BattleRoyaleController__disableRoyaleMode", 
    "_BattleRoyaleController__doSelectBattleRoyalePrb", 
    "_BattleRoyaleController__doSelectBattleRoyaleTournamentPrb", 
    "_BattleRoyaleController__doSelectRandomPrb", 
    "_BattleRoyaleController__enableRoyaleMode", 
    "_BattleRoyaleController__eventAvailabilityUpdate", 
    "_BattleRoyaleController__eventsCache", 
    "_BattleRoyaleController__getBattleRoyaleSettings", 
    "_BattleRoyaleController__getCachedSettings", 
    "_BattleRoyaleController__getIntroVideoURL", 
    "_BattleRoyaleController__getProgressionPointsPerPlace", 
    "_BattleRoyaleController__getTournamentBannerAvailability", 
    "_BattleRoyaleController__getTournamentBannerTimerDelta", 
    "_BattleRoyaleController__hangarsSpace", 
    "_BattleRoyaleController__initBalanceCurrencies", 
    "_BattleRoyaleController__isBattleRoyaleMode", 
    "_BattleRoyaleController__isBattleRoyaleTournamentMode", 
    "_BattleRoyaleController__itemsCache", 
    "_BattleRoyaleController__lobbyContext", 
    "_BattleRoyaleController__notificationsCtrl", 
    "_BattleRoyaleController__onChangeProfileAlias", 
    "_BattleRoyaleController__onCheckSceneChange", 
    "_BattleRoyaleController__onEventNotification", 
    "_BattleRoyaleController__onProfileStatisticDispose", 
    "_BattleRoyaleController__onProfileStatisticSelectBattlesType", 
    "_BattleRoyaleController__onProfileTechniqueDispose", 
    "_BattleRoyaleController__onProfileTechniqueSelectBattlesType", 
    "_BattleRoyaleController__onSelectVehicleInHangar", 
    "_BattleRoyaleController__onServerSettingsChanged", 
    "_BattleRoyaleController__onVehicleChanged", 
    "_BattleRoyaleController__progressionPointsConfig", 
    "_BattleRoyaleController__resetTimer", 
    "_BattleRoyaleController__selectBattleRoyaleTournament", 
    "_BattleRoyaleController__selectRoyaleBattle", 
    "_BattleRoyaleController__serverSettingsChangeBrowserHandler", 
    "_BattleRoyaleController__sessionProvider", 
    "_BattleRoyaleController__spaceSwitchController", 
    "_BattleRoyaleController__timerNotifier", 
    "_BattleRoyaleController__timerTick", 
    "_BattleRoyaleController__timerUpdate", 
    "_BattleRoyaleController__tokenIsValid", 
    "_BattleRoyaleController__updateBalanceCurrencies", 
    "_BattleRoyaleController__updateDynamicCurrencies", 
    "_BattleRoyaleController__updateEquipmentCount", 
    "_BattleRoyaleController__updateRoyale", 
    "_BattleRoyaleController__updateRoyaleSettings", 
    "_BattleRoyaleController__updateTournamentBannerState", 
    "_createSeason", 
    "_doLeaveBattleRoyalePrb", 
    "fightClick", 
    "fini", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeSettings", 
    "getModeState", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "init", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.game_control.season_provider.SeasonProvider", 
    "skeletons.gui.game_control.IBattleRoyaleController", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__analyzeClientSystem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__clearClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__disableRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__doSelectBattleRoyalePrb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__doSelectBattleRoyaleTournamentPrb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__doSelectRandomPrb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__enableRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__eventAvailabilityUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getBattleRoyaleSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getCachedSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getIntroVideoURL

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getProgressionPointsPerPlace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getTournamentBannerAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getTournamentBannerTimerDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__initBalanceCurrencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__isBattleRoyaleMode

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__isBattleRoyaleTournamentMode

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onChangeProfileAlias

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onCheckSceneChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onEventNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onProfileStatisticDispose

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onProfileStatisticSelectBattlesType

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onProfileTechniqueDispose

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onProfileTechniqueSelectBattlesType

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onSelectVehicleInHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__progressionPointsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__resetTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__selectBattleRoyaleTournament

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__selectRoyaleBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__serverSettingsChangeBrowserHandler

- Kind: method
- Signature: (self, browser, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__timerNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__timerTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__tokenIsValid

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateBalanceCurrencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateDynamicCurrencies

- Kind: method
- Signature: (self, currencies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateEquipmentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateRoyale

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateRoyaleSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateTournamentBannerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale._doLeaveBattleRoyalePrb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.fightClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control._BattleRoyale.showIntroWindow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

### battle_royale.gui.game_control.registerAwardControllerHandler

- Kind: function
- Signature: (handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.game_control.registerBRGameControllers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.game_control.registerBRProgressionAwardControllers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.game_control.registerGameControllers

- Kind: function
- Signature: (controllersList)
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

- battle_royale.gui.game_control.BRProgressionController — DECLARES_METHOD → battle_royale.gui.game_control.BRProgressionController._getQuestContainer (Runtime class dictionary)
- battle_royale.gui.game_control.BRProgressionController — INHERITS → battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests (Runtime class __bases__)
- battle_royale.gui.game_control.BRProgressionStageHandler — DECLARES_METHOD → battle_royale.gui.game_control.BRProgressionStageHandler._showAward (Runtime class dictionary)
- battle_royale.gui.game_control.BRProgressionStageHandler — INHERITS → gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- battle_royale.gui.game_control.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__clear (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__clearInternalData (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__doSelectRandomPrb (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__joinResult (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__leaveResult (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__notReadyResult (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__onClientUpdated (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__onCollectPrebattleInvites (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__onPrebattleAutoInvitesChanged (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__pushErrorSystemMessage (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__readyResult (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__selectRandom (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.getParticipants (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.getSelectedToken (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.getTokens (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.isAvailable (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.isSelected (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.join (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.leave (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.leaveBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.notReady (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.onAvatarBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.onDisconnected (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.onLobbyInited (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.ready (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.resetReady (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_METHOD → battle_royale.gui.game_control._BRTournament.updateParticipants (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament — DECLARES_PROPERTY → battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__tournamentComponent (Runtime property descriptor)
- battle_royale.gui.game_control._BRTournament — INHERITS → skeletons.gui.game_control.IBattleRoyaleTournamentController (Runtime class __bases__)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__analyzeClientSystem (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__clear (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__clearClientValues (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__disableRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__doSelectBattleRoyalePrb (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__doSelectBattleRoyaleTournamentPrb (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__doSelectRandomPrb (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__enableRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__eventAvailabilityUpdate (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getBattleRoyaleSettings (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getCachedSettings (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getIntroVideoURL (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getProgressionPointsPerPlace (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getTournamentBannerAvailability (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getTournamentBannerTimerDelta (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__initBalanceCurrencies (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__isBattleRoyaleTournamentMode (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onChangeProfileAlias (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onCheckSceneChange (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onEventNotification (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onProfileStatisticDispose (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onProfileStatisticSelectBattlesType (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onProfileTechniqueDispose (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onProfileTechniqueSelectBattlesType (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onSelectVehicleInHangar (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onServerSettingsChanged (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onVehicleChanged (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__progressionPointsConfig (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__resetTimer (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__serverSettingsChangeBrowserHandler (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__timerNotifier (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__timerTick (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__timerUpdate (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__tokenIsValid (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateBalanceCurrencies (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateDynamicCurrencies (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateEquipmentCount (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateRoyale (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateRoyaleSettings (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateTournamentBannerState (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._createSeason (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale._doLeaveBattleRoyalePrb (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.fightClick (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.fini (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getEndTime (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getModeSettings (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getModeState (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getPlayerLevelInfo (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getQuests (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getStartTime (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getStats (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.init (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.isActive (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.isEnabled (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.isStPatrick (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.onAccountBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.onAvatarBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.onDisconnected (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.onLobbyInited (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_METHOD → battle_royale.gui.game_control._BattleRoyale.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale — DECLARES_PROPERTY → battle_royale.gui.game_control._BattleRoyale.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.game_control._BattleRoyale — INHERITS → gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- battle_royale.gui.game_control._BattleRoyale — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- battle_royale.gui.game_control._BattleRoyale — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- battle_royale.gui.game_control._BattleRoyale — INHERITS → skeletons.gui.game_control.IBattleRoyaleController (Runtime class __bases__)
- battle_royale.gui.game_control — IMPORTS → battle_royale.gui.game_control.awards_controller (Runtime module namespace reference)
- battle_royale.gui.game_control — IMPORTS → battle_royale.gui.game_control.battle_royale_controller (Runtime module namespace reference)
- battle_royale.gui.game_control — IMPORTS → battle_royale.gui.game_control.battle_royale_tournament_controller (Runtime module namespace reference)
- battle_royale.gui.game_control — IMPORTS → battle_royale.gui.game_control.br_season_provider (Runtime module namespace reference)
- battle_royale.gui.game_control — IMPORTS → battle_royale.gui.game_control.br_vo_controller (Runtime module namespace reference)
- battle_royale.gui.game_control — IMPORTS → battle_royale.gui.game_control.progression_controller (Runtime module namespace reference)
- battle_royale.gui.game_control — IMPORTS → skeletons.gui.game_control (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:52Z | runtime_introspection | Read-only REPL inventory: 131 symbols and 136 relationships.
