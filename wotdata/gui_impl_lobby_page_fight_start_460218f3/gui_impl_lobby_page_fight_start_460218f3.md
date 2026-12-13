# gui.impl.lobby.page.fight_start runtime API

- Module: gui.impl.lobby.page.fight_start
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:25Z
- Symbols: 137
- Resources: 0

## Runtime symbols

### gui.impl.lobby.page.fight_start

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "FightStartModel", 
    "FightStartPresenter", 
    "IHangarGuiController", 
    "ILobbyContext", 
    "IPlatoonController", 
    "IPrbListener", 
    "LobbyStateFlags", 
    "PREBATTLE_TYPE", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "events", 
    "findExtensionTooltip", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "getEpicBattlesOnlyVehicleTooltipData", 
    "getLobbyStateMachine", 
    "getPreviewTooltipData", 
    "isNotPBSPreview", 
    "typing"
  ]
}

### gui.impl.lobby.page.fight_start.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.page.fight_start.FightStartModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getTooltip", 
    "setTooltip"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.page.fight_start.FightStartModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartModel"
}

### gui.impl.lobby.page.fight_start.FightStartModel.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartModel"
}

### gui.impl.lobby.page.fight_start.FightStartModel.setTooltip

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartModel"
}

### gui.impl.lobby.page.fight_start.FightStartPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_FightStartPresenter__createTooltipText", 
    "_FightStartPresenter__hangarGuiCtrl", 
    "_FightStartPresenter__lobbyContext", 
    "_FightStartPresenter__onUpdatePrbControls", 
    "_FightStartPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onFightButtonUpdate", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.page.fight_start.FightStartPresenter._FightStartPresenter__createTooltipText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartPresenter"
}

### gui.impl.lobby.page.fight_start.FightStartPresenter._FightStartPresenter__onUpdatePrbControls

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartPresenter"
}

### gui.impl.lobby.page.fight_start.FightStartPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartPresenter"
}

### gui.impl.lobby.page.fight_start.FightStartPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartPresenter"
}

### gui.impl.lobby.page.fight_start.FightStartPresenter._onFightButtonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartPresenter"
}

### gui.impl.lobby.page.fight_start.FightStartPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartPresenter"
}

### gui.impl.lobby.page.fight_start.FightStartPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.FightStartPresenter"
}

### gui.impl.lobby.page.fight_start.IHangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.page.fight_start.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.IHangarGuiController"
}

### gui.impl.lobby.page.fight_start.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.IHangarGuiController"
}

### gui.impl.lobby.page.fight_start.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.IHangarGuiController"
}

### gui.impl.lobby.page.fight_start.ILobbyContext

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

### gui.impl.lobby.page.fight_start.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ILobbyContext"
}

### gui.impl.lobby.page.fight_start.IPlatoonController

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

### gui.impl.lobby.page.fight_start.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPlatoonController"
}

### gui.impl.lobby.page.fight_start.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.page.fight_start.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.IPrbListener"
}

### gui.impl.lobby.page.fight_start.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.IPrbListener"
}

### gui.impl.lobby.page.fight_start.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPrbListener"
}

### gui.impl.lobby.page.fight_start.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.IPrbListener"
}

### gui.impl.lobby.page.fight_start.LobbyStateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

### gui.impl.lobby.page.fight_start.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.impl.lobby.page.fight_start.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.page.fight_start.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.fight_start.ViewComponent"
}

### gui.impl.lobby.page.fight_start.findExtensionTooltip

- Kind: function
- Signature: (pValidation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.page.fight_start.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.impl.lobby.page.fight_start.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.impl.lobby.page.fight_start.getEpicBattlesOnlyVehicleTooltipData

- Kind: function
- Signature: (result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.page.fight_start.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.page.fight_start.getPreviewTooltipData

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.page.fight_start.isNotPBSPreview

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

- gui.impl.lobby.page.fight_start.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.FightStartModel — DECLARES_METHOD → gui.impl.lobby.page.fight_start.FightStartModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartModel — DECLARES_METHOD → gui.impl.lobby.page.fight_start.FightStartModel.getTooltip (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartModel — DECLARES_METHOD → gui.impl.lobby.page.fight_start.FightStartModel.setTooltip (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.FightStartPresenter — DECLARES_METHOD → gui.impl.lobby.page.fight_start.FightStartPresenter._FightStartPresenter__createTooltipText (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartPresenter — DECLARES_METHOD → gui.impl.lobby.page.fight_start.FightStartPresenter._FightStartPresenter__onUpdatePrbControls (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartPresenter — DECLARES_METHOD → gui.impl.lobby.page.fight_start.FightStartPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartPresenter — DECLARES_METHOD → gui.impl.lobby.page.fight_start.FightStartPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartPresenter — DECLARES_METHOD → gui.impl.lobby.page.fight_start.FightStartPresenter._onFightButtonUpdate (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartPresenter — DECLARES_METHOD → gui.impl.lobby.page.fight_start.FightStartPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.FightStartPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.fight_start.FightStartPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.FightStartPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.FightStartPresenter — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.IHangarGuiController — DECLARES_PROPERTY → gui.impl.lobby.page.fight_start.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.IHangarGuiController — DECLARES_PROPERTY → gui.impl.lobby.page.fight_start.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.IHangarGuiController — DECLARES_PROPERTY → gui.impl.lobby.page.fight_start.IHangarGuiController.sfController (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.page.fight_start.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.page.fight_start.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.IPrbListener — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPrbListener — DECLARES_METHOD → gui.impl.lobby.page.fight_start.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.IPrbListener — DECLARES_PROPERTY → gui.impl.lobby.page.fight_start.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.IPrbListener — DECLARES_PROPERTY → gui.impl.lobby.page.fight_start.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.LobbyStateFlags — INHERITS → frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.fight_start.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.fight_start.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.fight_start.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.fight_start.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.fight_start — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.impl.lobby.page.fight_start — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.page.fight_start — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.page.fight_start — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.page.fight_start — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:51Z | runtime_introspection | Read-only REPL inventory: 137 symbols and 134 relationships.
- 2026-12-13T12:24:25Z | runtime_introspection | Read-only REPL inventory: 137 symbols and 134 relationships.
