# gui.impl.lobby.page.platoon_presenter runtime API

- Module: gui.impl.lobby.page.platoon_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:00:52Z
- Symbols: 158
- Resources: 0

## Runtime symbols

### gui.impl.lobby.page.platoon_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BigWorld", 
    "EPlatoonButtonState", 
    "EVENT_BUS_SCOPE", 
    "IAppLoader", 
    "IGlobalListener", 
    "IHangarGuiController", 
    "IPlatoonController", 
    "PREBATTLE_TYPE", 
    "PlatoonMemberModel", 
    "PlatoonModel", 
    "PlatoonPresenter", 
    "PopoverParams", 
    "QUEUE_TYPE", 
    "R", 
    "SquadManStates", 
    "VIEW_ALIAS", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "events", 
    "json", 
    "t"
  ]
}

### gui.impl.lobby.page.platoon_presenter.EPlatoonButtonState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CREATE_STATE", 
    "IN_PLATOON_STATE", 
    "SEARCHING_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.page.platoon_presenter.EVENT_BUS_SCOPE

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

### gui.impl.lobby.page.platoon_presenter.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IAppLoader"
}

### gui.impl.lobby.page.platoon_presenter.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.page.platoon_presenter.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IGlobalListener"
}

### gui.impl.lobby.page.platoon_presenter.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IGlobalListener"
}

### gui.impl.lobby.page.platoon_presenter.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IGlobalListener"
}

### gui.impl.lobby.page.platoon_presenter.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IGlobalListener"
}

### gui.impl.lobby.page.platoon_presenter.IHangarGuiController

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

### gui.impl.lobby.page.platoon_presenter.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IHangarGuiController"
}

### gui.impl.lobby.page.platoon_presenter.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IHangarGuiController"
}

### gui.impl.lobby.page.platoon_presenter.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IHangarGuiController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController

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

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.IPlatoonController"
}

### gui.impl.lobby.page.platoon_presenter.PREBATTLE_TYPE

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

### gui.impl.lobby.page.platoon_presenter.PlatoonMemberModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "EMPTY", 
    "IN_BATTLE", 
    "NOT_READY", 
    "READY", 
    "SEARCHING", 
    "_initialize", 
    "getState", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.page.platoon_presenter.PlatoonMemberModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonMemberModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonMemberModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonMemberModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonMemberModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonMemberModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "CREATE", 
    "DISABLED", 
    "IN_PLATOON", 
    "SEARCHING", 
    "_initialize", 
    "getCommanderIndex", 
    "getMembers", 
    "getMembersType", 
    "getPlayerIndex", 
    "getState", 
    "getTooltipBody", 
    "getTooltipHeader", 
    "getTooltipParams", 
    "getUseWelcomeLayout", 
    "onInPlatoonAction", 
    "setCommanderIndex", 
    "setMembers", 
    "setPlayerIndex", 
    "setState", 
    "setTooltipBody", 
    "setTooltipHeader", 
    "setTooltipParams", 
    "setUseWelcomeLayout"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.getCommanderIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.getMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.getMembersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.getPlayerIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.getTooltipBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.getTooltipHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.getTooltipParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.getUseWelcomeLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.setCommanderIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.setMembers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.setPlayerIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.setTooltipBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.setTooltipHeader

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.setTooltipParams

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonModel.setUseWelcomeLayout

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonModel"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_PlatoonPresenter__appLoader", 
    "_PlatoonPresenter__getPlayerIndex", 
    "_PlatoonPresenter__getTooltip", 
    "_PlatoonPresenter__hangarGuiCtrl", 
    "_PlatoonPresenter__isNotAllowedQueueType", 
    "_PlatoonPresenter__onUpdatePrbControls", 
    "_PlatoonPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_initialize", 
    "_onInPlatoonAction", 
    "_onLoading", 
    "_onUpdatePlatoon", 
    "createPopOver", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPrbEntitySwitched", 
    "onUnitSizeChanged", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._PlatoonPresenter__getPlayerIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._PlatoonPresenter__getTooltip

- Kind: method
- Signature: (self, extendedSquadInfoVo, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._PlatoonPresenter__isNotAllowedQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._PlatoonPresenter__onUpdatePrbControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._onInPlatoonAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._onUpdatePlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.onArenaJoinFailure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.onDequeued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.onEnqueueError

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.onEnqueued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.onKickedFromArena

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.onKickedFromQueue

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
}

### gui.impl.lobby.page.platoon_presenter.PopoverParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PopoverParams(bbox, direction)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bbox", 
    "direction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.page.platoon_presenter.PopoverParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PopoverParams"
}

### gui.impl.lobby.page.platoon_presenter.PopoverParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PopoverParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PopoverParams"
}

### gui.impl.lobby.page.platoon_presenter.PopoverParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PopoverParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PopoverParams"
}

### gui.impl.lobby.page.platoon_presenter.PopoverParams.bbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PopoverParams"
}

### gui.impl.lobby.page.platoon_presenter.PopoverParams.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.platoon_presenter.PopoverParams"
}

### gui.impl.lobby.page.platoon_presenter.QUEUE_TYPE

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

### gui.impl.lobby.page.platoon_presenter.SquadManStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "EMPTY", 
    "IN_BATTLE", 
    "NOT_READY", 
    "NOT_READY_PLAYER", 
    "READY", 
    "SEARCHING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.page.platoon_presenter.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent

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

### gui.impl.lobby.page.platoon_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

### gui.impl.lobby.page.platoon_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.platoon_presenter.ViewComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.page.platoon_presenter.EPlatoonButtonState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.IHangarGuiController — DECLARES_PROPERTY → gui.impl.lobby.page.platoon_presenter.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.impl.lobby.page.platoon_presenter.IHangarGuiController — DECLARES_PROPERTY → gui.impl.lobby.page.platoon_presenter.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.impl.lobby.page.platoon_presenter.IHangarGuiController — DECLARES_PROPERTY → gui.impl.lobby.page.platoon_presenter.IHangarGuiController.sfController (Runtime property descriptor)
- gui.impl.lobby.page.platoon_presenter.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.PlatoonMemberModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonMemberModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonMemberModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonMemberModel.getState (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonMemberModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonMemberModel.setState (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonMemberModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.getCommanderIndex (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.getMembers (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.getMembersType (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.getPlayerIndex (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.getState (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.getTooltipBody (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.getTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.getTooltipParams (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.getUseWelcomeLayout (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.setCommanderIndex (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.setMembers (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.setPlayerIndex (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.setState (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.setTooltipBody (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.setTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.setTooltipParams (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonModel.setUseWelcomeLayout (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._PlatoonPresenter__getPlayerIndex (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._PlatoonPresenter__getTooltip (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._PlatoonPresenter__isNotAllowedQueueType (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._PlatoonPresenter__onUpdatePrbControls (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._initialize (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._onInPlatoonAction (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter._onUpdatePlatoon (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.onArenaJoinFailure (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.onDequeued (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.onEnqueueError (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.onEnqueued (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.onKickedFromArena (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.onKickedFromQueue (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.onUnitSizeChanged (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.PlatoonPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.PopoverParams — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PopoverParams._asdict (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PopoverParams — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PopoverParams._make (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PopoverParams — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.PopoverParams._replace (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.PopoverParams — DECLARES_PROPERTY → gui.impl.lobby.page.platoon_presenter.PopoverParams.bbox (Runtime property descriptor)
- gui.impl.lobby.page.platoon_presenter.PopoverParams — DECLARES_PROPERTY → gui.impl.lobby.page.platoon_presenter.PopoverParams.direction (Runtime property descriptor)
- gui.impl.lobby.page.platoon_presenter.PopoverParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.SquadManStates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.platoon_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.platoon_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.platoon_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.platoon_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.platoon_presenter — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.page.platoon_presenter — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.page.platoon_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.page.platoon_presenter — IMPORTS → json (Runtime module namespace reference)
- gui.impl.lobby.page.platoon_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:52Z | runtime_introspection | Read-only REPL inventory: 158 symbols and 165 relationships.
