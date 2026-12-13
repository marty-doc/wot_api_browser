# gui.impl.lobby.platoon.view.platoon_welcome_view runtime API

- Module: gui.impl.lobby.platoon.view.platoon_welcome_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:01:43Z
- Symbols: 211
- Resources: 0

## Runtime symbols

### gui.impl.lobby.platoon.view.platoon_welcome_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AlertTooltip", 
    "BonusState", 
    "Configs", 
    "ILobbyContext", 
    "IPlatoonController", 
    "PlatoonDropdownEvent", 
    "PlatoonDropdownModel", 
    "QUEUE_TYPE", 
    "R", 
    "REQUEST_TYPE", 
    "SearchView", 
    "SquadBonusTooltipContent", 
    "TiersFilterSubview", 
    "TiersLimitSubview", 
    "ViewImpl", 
    "ViewSettings", 
    "WelcomeView", 
    "_logger", 
    "backport", 
    "dependency", 
    "g_eventBus", 
    "getPlatoonBonusState", 
    "logging", 
    "strButtons"
  ]
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.BonusState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "NO_BONUS", 
    "PREM_CREDITS_BONUS", 
    "SQUAD_CREDITS_BONUS", 
    "XP_BONUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext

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

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "NAME"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_initialize", 
    "createPlatoon", 
    "createPlatoonForSeven", 
    "createPlatoonForTwo", 
    "findPlatoon", 
    "getBackgroundImage", 
    "getBattleType", 
    "getCreatePlatoonForSevenType", 
    "getCreatePlatoonForTwoType", 
    "getCreatePlatoonType", 
    "getFindPlatoonType", 
    "getHasCreditsBonus", 
    "getHasXpBonus", 
    "getIsRibbonVisible", 
    "getIsSettingsVisible", 
    "onOutsideClick", 
    "setBackgroundImage", 
    "setBattleType", 
    "setHasCreditsBonus", 
    "setHasXpBonus", 
    "setIsRibbonVisible", 
    "setIsSettingsVisible"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.createPlatoon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.createPlatoonForSeven

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.createPlatoonForTwo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.findPlatoon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getBackgroundImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getBattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getCreatePlatoonForSevenType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getCreatePlatoonForTwoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getCreatePlatoonType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getFindPlatoonType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getHasCreditsBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getHasXpBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getIsRibbonVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getIsSettingsVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setBackgroundImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setBattleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setHasCreditsBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setHasXpBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setIsRibbonVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setIsSettingsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "QUEUE_INFO_UPDATE_TIME", 
    "_SearchView__addListeners", 
    "_SearchView__askForPlayerQueueInfo", 
    "_SearchView__cancelSearch", 
    "_SearchView__initButtons", 
    "_SearchView__onOutsideClick", 
    "_SearchView__onQueueInfoReceived", 
    "_SearchView__platoonCtrl", 
    "_SearchView__removeListeners", 
    "_SearchView__updateEstimatedTime", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_layoutID", 
    "_onLoading", 
    "_setBackgroundImage", 
    "_viewModelClass", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "resetState", 
    "searchTimestamp", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__askForPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__initButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__onOutsideClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__onQueueInfoReceived

- Kind: method
- Signature: (self, queueInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__updateEstimatedTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._setBackgroundImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView.resetState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_SquadBonusTooltipContent__eventsCache", 
    "_SquadBonusTooltipContent__hangarGuiCtrl", 
    "_SquadBonusTooltipContent__lobbyContext", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_TiersFilterSubview__addListeners", 
    "_TiersFilterSubview__createTierButton", 
    "_TiersFilterSubview__isTierAvailable", 
    "_TiersFilterSubview__itemsCache", 
    "_TiersFilterSubview__lobbyContext", 
    "_TiersFilterSubview__onSettingsChanged", 
    "_TiersFilterSubview__onSwitchTier", 
    "_TiersFilterSubview__onSwitchVoiceChat", 
    "_TiersFilterSubview__platoonCtrl", 
    "_TiersFilterSubview__removeListeners", 
    "_TiersFilterSubview__settingsCore", 
    "_TiersFilterSubview__updateTierSettings", 
    "_TiersFilterSubview__updateVoiceChat", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__createTierButton

- Kind: method
- Signature: (tierArray, tier, isTierAvailable, isSelected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__isTierAvailable

- Kind: method
- Signature: (self, tier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__onSwitchTier

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__onSwitchVoiceChat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__updateTierSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__updateVoiceChat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview.update

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_TiersLimitSubview__addListeners", 
    "_TiersLimitSubview__lobbyContext", 
    "_TiersLimitSubview__onMembersUpdate", 
    "_TiersLimitSubview__onReset", 
    "_TiersLimitSubview__onServerSettingsChange", 
    "_TiersLimitSubview__onSettingsChanged", 
    "_TiersLimitSubview__onShow", 
    "_TiersLimitSubview__platoonCtrl", 
    "_TiersLimitSubview__removeListeners", 
    "_TiersLimitSubview__settingsCore", 
    "_TiersLimitSubview__updateSettingsButtonIsPressedState", 
    "_TiersLimitSubview__updateTierFilterString", 
    "_TiersLimitSubview__updateViewModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createToolTipContent", 
    "hideSettings", 
    "resetState", 
    "setShowCallback", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__updateSettingsButtonIsPressedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__updateTierFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.hideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.resetState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.setShowCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.update

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_WelcomeView__lobbyContext", 
    "_WelcomeView__onAvailableTiersForSearchChanged", 
    "_WelcomeView__onCreate", 
    "_WelcomeView__onServerSettingsChange", 
    "_WelcomeView__platoonCtrl", 
    "_WelcomeView__showSettingsCallback", 
    "_WelcomeView__updateFindButton", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initButtons", 
    "_layoutID", 
    "_onFind", 
    "_onLoading", 
    "_onOutsideClick", 
    "_removeListeners", 
    "_setBattleTypeRelatedProps", 
    "_viewModelClass", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "hideSettings", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__onCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__showSettingsCallback

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__updateFindButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._initButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._onFind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._onOutsideClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._setBattleTypeRelatedProps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.hideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
}

### gui.impl.lobby.platoon.view.platoon_welcome_view._logger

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

### gui.impl.lobby.platoon.view.platoon_welcome_view.getPlatoonBonusState

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.AlertTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.BonusState — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getBattleType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getCreatePlatoonForSevenType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getCreatePlatoonForTwoType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getCreatePlatoonType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getFindPlatoonType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getHasCreditsBonus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getHasXpBonus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getIsRibbonVisible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.getIsSettingsVisible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setBattleType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setHasCreditsBonus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setHasXpBonus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setIsRibbonVisible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.setIsSettingsVisible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.createPlatoon (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.createPlatoonForSeven (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.createPlatoonForTwo (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel.findPlatoon (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.PlatoonDropdownModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__askForPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__initButtons (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__onOutsideClick (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__onQueueInfoReceived (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._SearchView__updateEstimatedTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView.resetState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView._viewModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SearchView — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.SquadBonusTooltipContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__createTierButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__isTierAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__onSwitchTier (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__onSwitchVoiceChat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__updateTierSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._TiersFilterSubview__updateVoiceChat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersFilterSubview — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onReset (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__onShow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__updateSettingsButtonIsPressedState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__updateTierFilterString (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._TiersLimitSubview__updateViewModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.hideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.resetState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.setShowCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.TiersLimitSubview — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__onCreate (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__showSettingsCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._WelcomeView__updateFindButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._initButtons (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._onFind (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._onOutsideClick (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.hideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView._viewModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_welcome_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.platoon.view.platoon_welcome_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_welcome_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_welcome_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:01:43Z | runtime_introspection | Read-only REPL inventory: 211 symbols and 214 relationships.
