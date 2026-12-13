# gui.shared.gui_items.dossier runtime API

- Module: gui.shared.gui_items.dossier
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:06Z
- Symbols: 299
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "AccountDossier", 
    "ClubDossier", 
    "ClubMemberDossier", 
    "CrewValidator", 
    "DOSSIER_TYPE", 
    "Dict", 
    "FortDossier", 
    "GUIItem", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "List", 
    "MENU", 
    "Optional", 
    "Tankman", 
    "TankmanDossier", 
    "VehicleDossier", 
    "_Dossier", 
    "_SECONDS_IN_MINUTE", 
    "absolute_import", 
    "achievements", 
    "backport", 
    "dependency", 
    "division", 
    "dossiers2", 
    "dumpDossier", 
    "factories", 
    "getAchievementFactory", 
    "i18n", 
    "loadDossier", 
    "math", 
    "old_div", 
    "pickle", 
    "stats", 
    "tankmen", 
    "time_utils", 
    "viewitems"
  ]
}

### gui.shared.gui_items.dossier.AccountDossier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_getDossierItem", 
    "_makeSeasonDossier", 
    "getGlobalRating", 
    "getRated7x7SeasonDossier", 
    "getRated7x7Seasons", 
    "itemsCache", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier._Dossier", 
    "gui.shared.gui_items.dossier.stats.AccountDossierStats"
  ]
}

### gui.shared.gui_items.dossier.AccountDossier._getDossierItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.AccountDossier"
}

### gui.shared.gui_items.dossier.AccountDossier._makeSeasonDossier

- Kind: method
- Signature: (self, dossierDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.AccountDossier"
}

### gui.shared.gui_items.dossier.AccountDossier.getGlobalRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.AccountDossier"
}

### gui.shared.gui_items.dossier.AccountDossier.getRated7x7SeasonDossier

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.AccountDossier"
}

### gui.shared.gui_items.dossier.AccountDossier.getRated7x7Seasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.AccountDossier"
}

### gui.shared.gui_items.dossier.AccountDossier.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.AccountDossier"
}

### gui.shared.gui_items.dossier.AccountDossier.unpack

- Kind: method
- Signature: (dossierCD, playerDBID, seasons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.AccountDossier"
}

### gui.shared.gui_items.dossier.ClubDossier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getDossierItem", 
    "getClubDbID", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier._Dossier", 
    "gui.shared.gui_items.dossier.stats.ClubDossierStats"
  ]
}

### gui.shared.gui_items.dossier.ClubDossier._getDossierItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ClubDossier"
}

### gui.shared.gui_items.dossier.ClubDossier.getClubDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ClubDossier"
}

### gui.shared.gui_items.dossier.ClubDossier.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ClubDossier"
}

### gui.shared.gui_items.dossier.ClubDossier.unpack

- Kind: method
- Signature: (dossierCD, clubDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ClubDossier"
}

### gui.shared.gui_items.dossier.ClubMemberDossier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getDossierItem", 
    "getClubDbID", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier._Dossier", 
    "gui.shared.gui_items.dossier.stats.ClubMemberDossierStats"
  ]
}

### gui.shared.gui_items.dossier.ClubMemberDossier._getDossierItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ClubMemberDossier"
}

### gui.shared.gui_items.dossier.ClubMemberDossier.getClubDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ClubMemberDossier"
}

### gui.shared.gui_items.dossier.ClubMemberDossier.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ClubMemberDossier"
}

### gui.shared.gui_items.dossier.ClubMemberDossier.unpack

- Kind: method
- Signature: (dossierCD, clubDbID, memberDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ClubMemberDossier"
}

### gui.shared.gui_items.dossier.CrewValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_isTankmanOk", 
    "validateCrew", 
    "validateCrewSlot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.CrewValidator._isTankmanOk

- Kind: method
- Signature: (self, tmanDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.CrewValidator"
}

### gui.shared.gui_items.dossier.CrewValidator.validateCrew

- Kind: method
- Signature: (self, crew)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.CrewValidator"
}

### gui.shared.gui_items.dossier.CrewValidator.validateCrewSlot

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.CrewValidator"
}

### gui.shared.gui_items.dossier.DOSSIER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACCOUNT", 
    "CLAN", 
    "CLUB", 
    "FORTIFIED_REGIONS", 
    "RATED7X7", 
    "TANKMAN", 
    "VEHICLE"
  ], 
  "bases": []
}

### gui.shared.gui_items.dossier.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### gui.shared.gui_items.dossier.FortDossier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getDossierItem", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier._Dossier", 
    "gui.shared.gui_items.dossier.stats.FortDossierStats"
  ]
}

### gui.shared.gui_items.dossier.FortDossier._getDossierItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.FortDossier"
}

### gui.shared.gui_items.dossier.FortDossier.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.FortDossier"
}

### gui.shared.gui_items.dossier.FortDossier.unpack

- Kind: method
- Signature: (dossierCD, playerDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.FortDossier"
}

### gui.shared.gui_items.dossier.GUIItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_compare", 
    "_intCD", 
    "_strCD", 
    "innationID", 
    "intCD", 
    "intCDO", 
    "itemTypeID", 
    "itemTypeName", 
    "itemsFactory", 
    "nationID", 
    "nationName", 
    "nationUserName", 
    "strCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.GUIItem._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

### gui.shared.gui_items.dossier.GUIItem.innationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

### gui.shared.gui_items.dossier.GUIItem.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

### gui.shared.gui_items.dossier.GUIItem.intCDO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

### gui.shared.gui_items.dossier.GUIItem.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

### gui.shared.gui_items.dossier.GUIItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

### gui.shared.gui_items.dossier.GUIItem.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

### gui.shared.gui_items.dossier.GUIItem.nationName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

### gui.shared.gui_items.dossier.GUIItem.nationUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

### gui.shared.gui_items.dossier.GUIItem.strCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.GUIItem"
}

### gui.shared.gui_items.dossier.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.gui_items.dossier.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.IItemsCache"
}

### gui.shared.gui_items.dossier.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IItemsCache"
}

### gui.shared.gui_items.dossier.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IItemsCache"
}

### gui.shared.gui_items.dossier.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.IItemsCache"
}

### gui.shared.gui_items.dossier.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IItemsCache"
}

### gui.shared.gui_items.dossier.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IItemsCache"
}

### gui.shared.gui_items.dossier.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.IItemsCache"
}

### gui.shared.gui_items.dossier.ILobbyContext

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

### gui.shared.gui_items.dossier.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.ILobbyContext"
}

### gui.shared.gui_items.dossier.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.gui_items.dossier.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.IWotPlusController"
}

### gui.shared.gui_items.dossier.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### gui.shared.gui_items.dossier.MENU

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER

### gui.shared.gui_items.dossier.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.MENU"
}

### gui.shared.gui_items.dossier.Tankman

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 136, 
  "attribute_names": [
    "NO_VEHICLE_INV_ID", 
    "ROLES", 
    "TANKMEN_ROLES_ORDER", 
    "_NON_COMMANDER_SKILLS", 
    "_Tankman__brotherhoodMarkedAsActive", 
    "_Tankman__descriptor", 
    "_Tankman__packSkill", 
    "_bonusSkills", 
    "_buildSkills", 
    "_buildSkillsMap", 
    "_combinedRoles", 
    "_comparator", 
    "_compare", 
    "_dismissedAt", 
    "_equippedSkinID", 
    "_invID", 
    "_isDismissed", 
    "_itemTypeID", 
    "_itemTypeName", 
    "_itemsCache", 
    "_nationID", 
    "_skills", 
    "_skillsMap", 
    "_skinID", 
    "_vehicleBonuses", 
    "_vehicleDescr", 
    "_vehicleInvID", 
    "_vehicleNativeDescr", 
    "_vehicleSlotIdx", 
    "allSkillsLearned", 
    "availableSkills", 
    "bigIconDynAccessorWithSkin", 
    "bonusRoles", 
    "bonusSkills", 
    "bonusSkillsCount", 
    "bonusSkillsCountByRole", 
    "bonusSkillsLevels", 
    "bonusSlotsLevels", 
    "brotherhoodIsActive", 
    "buildBonusSkills", 
    "canHaveBoosterBonus", 
    "canLearnSkills", 
    "canUseSkillsInCurrentVehicle", 
    "combinedRoles", 
    "crewLevelIncrease", 
    "currentVehicleSkillsEfficiency", 
    "descriptor", 
    "dismissedAt", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "efficiencyRoleLevel", 
    "extensionLessIcon", 
    "extensionLessIconRank", 
    "firstUserName", 
    "freeSkills", 
    "freeSkillsCount", 
    "freeSkillsNames", 
    "fullUserName", 
    "getDescription", 
    "getExtensionLessIconWithSkin", 
    "getFullUserNameWithSkin", 
    "getKpi", 
    "getNextLevelXpCost", 
    "getNextSkillXpCost", 
    "getPossibleSkills", 
    "getPossibleSkillsByRole", 
    "getVehicle", 
    "hasLowEfficiencyOnCurrentVehicle", 
    "hasNewSkill", 
    "hasSkillToLearn", 
    "icon", 
    "iconRank", 
    "invID", 
    "isDismissed", 
    "isFemale", 
    "isInNativeTank", 
    "isInPremiumTank", 
    "isInSkin", 
    "isInTank", 
    "isLockedByVehicle", 
    "isMaxCurrentVehicleSkillsEfficiency", 
    "isMaxRoleEfficiency", 
    "isMaxRoleLevel", 
    "isMaxSkillEfficiency", 
    "isRestorable", 
    "isSearchableByName", 
    "isSearchableBySkinName", 
    "isUntrained", 
    "itemTypeID", 
    "itemTypeName", 
    "lastUserName", 
    "loreDescription", 
    "maxSkillsCount", 
    "nationID", 
    "nativeTankRealRoleLevel", 
    "newBonusSkillsCountByRole", 
    "newFreeSkillsCount", 
    "newSkillsCount", 
    "rankUserName", 
    "realRoleLevel", 
    "rebuildSkills", 
    "role", 
    "roleLevel", 
    "roleUserName", 
    "roles", 
    "rolesInNativeVehicle", 
    "selectedFreeSkillsCount", 
    "setBrotherhoodActivity", 
    "setCombinedRoles", 
    "skillAlreadyLearned", 
    "skillIsInProgress", 
    "skillRoles", 
    "skills", 
    "skillsCount", 
    "skillsEfficiency", 
    "skillsEfficiencyXP", 
    "skillsInProgress", 
    "skillsLevels", 
    "skillsMap", 
    "skin", 
    "skinID", 
    "updateBonusesFromVehicle", 
    "vehicleBonuses", 
    "vehicleDescr", 
    "vehicleInvID", 
    "vehicleNativeDescr", 
    "vehicleNativeType", 
    "vehicleSlotIdx"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.dossier.Tankman._Tankman__packSkill

- Kind: method
- Signature: (self, skillItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman._buildSkills

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman._buildSkillsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman._equippedSkinID

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.allSkillsLearned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.availableSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.bigIconDynAccessorWithSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.bonusRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.bonusSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.bonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.bonusSlotsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.brotherhoodIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.buildBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.canHaveBoosterBonus

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.canLearnSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.canUseSkillsInCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.combinedRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.currentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.dismissedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.efficiencyRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.extensionLessIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.extensionLessIconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.firstUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.freeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.freeSkillsNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.fullUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.getExtensionLessIconWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.getFullUserNameWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.getKpi

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.getNextLevelXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.getNextSkillXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.getPossibleSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.getPossibleSkillsByRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.hasLowEfficiencyOnCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.hasNewSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.hasSkillToLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.iconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.isDismissed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.isFemale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.isInNativeTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.isInPremiumTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.isInSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.isInTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.isLockedByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.isMaxRoleEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.isMaxRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.isMaxSkillEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.isSearchableByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.isSearchableBySkinName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.isUntrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.lastUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.loreDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.nativeTankRealRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.newBonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.newSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.rankUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.realRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.rebuildSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.roleUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.roles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.rolesInNativeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.setBrotherhoodActivity

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.setCombinedRoles

- Kind: method
- Signature: (self, combinedRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.skillAlreadyLearned

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.skillIsInProgress

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.skillRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.skillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.skillsEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.skillsInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.skillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.skillsMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.skinID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.updateBonusesFromVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.vehicleBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.vehicleDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.vehicleInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.vehicleNativeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.vehicleNativeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.Tankman.vehicleSlotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.Tankman"
}

### gui.shared.gui_items.dossier.TankmanDossier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "PREMIUM_TANK_DEFAULT_CREW_XP_FACTOR", 
    "_TankmanDossier__formatValueForUI", 
    "_TankmanDossier__getBattlesLeftOnPremiumVehicle", 
    "_TankmanDossier__getCurrentSkillIcon", 
    "_TankmanDossier__getNextSkillBattlesLeft", 
    "_TankmanDossier__isNewSkillReady", 
    "_TankmanDossier__packStat", 
    "_TankmanDossier__packWotPlus", 
    "_getDossierItem", 
    "_getStudyingBlock", 
    "_wotPlusCtrl", 
    "getAvgXP", 
    "getBattlesCount", 
    "getStats", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier._Dossier", 
    "gui.shared.gui_items.dossier.stats.TankmanDossierStats"
  ]
}

### gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__formatValueForUI

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

### gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__getBattlesLeftOnPremiumVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

### gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__getCurrentSkillIcon

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

### gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__getNextSkillBattlesLeft

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

### gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__isNewSkillReady

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

### gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__packStat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

### gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__packWotPlus

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

### gui.shared.gui_items.dossier.TankmanDossier._getDossierItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

### gui.shared.gui_items.dossier.TankmanDossier._getStudyingBlock

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

### gui.shared.gui_items.dossier.TankmanDossier.getAvgXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

### gui.shared.gui_items.dossier.TankmanDossier.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

### gui.shared.gui_items.dossier.TankmanDossier.getStats

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

### gui.shared.gui_items.dossier.TankmanDossier.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

### gui.shared.gui_items.dossier.TankmanDossier.unpack

- Kind: method
- Signature: (tmanCompDescr, dossierCD, extDossierDump)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.TankmanDossier"
}

### gui.shared.gui_items.dossier.VehicleDossier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getDossierItem", 
    "getCompactDescriptor", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier._Dossier", 
    "gui.shared.gui_items.dossier.stats.VehicleDossierStats"
  ]
}

### gui.shared.gui_items.dossier.VehicleDossier._getDossierItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.VehicleDossier"
}

### gui.shared.gui_items.dossier.VehicleDossier.getCompactDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.VehicleDossier"
}

### gui.shared.gui_items.dossier.VehicleDossier.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.VehicleDossier"
}

### gui.shared.gui_items.dossier.VehicleDossier.unpack

- Kind: method
- Signature: (dossierCD, vehTypeCD, playerDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.VehicleDossier"
}

### gui.shared.gui_items.dossier._Dossier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_dossier", 
    "_dossierType", 
    "_playerDBID", 
    "getBlock", 
    "getDossierDescr", 
    "getDossierType", 
    "getPlayerDBID", 
    "getRecordValue", 
    "isCurrentUser", 
    "isInRoaming", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.dossier._Dossier.getBlock

- Kind: method
- Signature: (self, blockName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier._Dossier"
}

### gui.shared.gui_items.dossier._Dossier.getDossierDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier._Dossier"
}

### gui.shared.gui_items.dossier._Dossier.getDossierType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier._Dossier"
}

### gui.shared.gui_items.dossier._Dossier.getPlayerDBID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier._Dossier"
}

### gui.shared.gui_items.dossier._Dossier.getRecordValue

- Kind: method
- Signature: (self, blockName, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier._Dossier"
}

### gui.shared.gui_items.dossier._Dossier.isCurrentUser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier._Dossier"
}

### gui.shared.gui_items.dossier._Dossier.isInRoaming

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier._Dossier"
}

### gui.shared.gui_items.dossier._SECONDS_IN_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.dossier.dumpDossier

- Kind: function
- Signature: (dossierItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.dossier.getAchievementFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.dossier.loadDossier

- Kind: function
- Signature: (dumpData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.dossier.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.dossier.viewitems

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

- gui.shared.gui_items.dossier.AccountDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.AccountDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.dossier.AccountDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.AccountDossier._makeSeasonDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.AccountDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.AccountDossier.getGlobalRating (Runtime class dictionary)
- gui.shared.gui_items.dossier.AccountDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.AccountDossier.getRated7x7SeasonDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.AccountDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.AccountDossier.getRated7x7Seasons (Runtime class dictionary)
- gui.shared.gui_items.dossier.AccountDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.AccountDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.dossier.AccountDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.AccountDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.dossier.AccountDossier — INHERITS → gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.dossier.AccountDossier — INHERITS → gui.shared.gui_items.dossier.stats.AccountDossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.ClubDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.ClubDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.dossier.ClubDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.ClubDossier.getClubDbID (Runtime class dictionary)
- gui.shared.gui_items.dossier.ClubDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.ClubDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.dossier.ClubDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.ClubDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.dossier.ClubDossier — INHERITS → gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.dossier.ClubDossier — INHERITS → gui.shared.gui_items.dossier.stats.ClubDossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.ClubMemberDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.ClubMemberDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.dossier.ClubMemberDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.ClubMemberDossier.getClubDbID (Runtime class dictionary)
- gui.shared.gui_items.dossier.ClubMemberDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.ClubMemberDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.dossier.ClubMemberDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.ClubMemberDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.dossier.ClubMemberDossier — INHERITS → gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.dossier.ClubMemberDossier — INHERITS → gui.shared.gui_items.dossier.stats.ClubMemberDossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.CrewValidator — DECLARES_METHOD → gui.shared.gui_items.dossier.CrewValidator._isTankmanOk (Runtime class dictionary)
- gui.shared.gui_items.dossier.CrewValidator — DECLARES_METHOD → gui.shared.gui_items.dossier.CrewValidator.validateCrew (Runtime class dictionary)
- gui.shared.gui_items.dossier.CrewValidator — DECLARES_METHOD → gui.shared.gui_items.dossier.CrewValidator.validateCrewSlot (Runtime class dictionary)
- gui.shared.gui_items.dossier.CrewValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.gui_items.dossier.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- gui.shared.gui_items.dossier.FortDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.FortDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.dossier.FortDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.FortDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.dossier.FortDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.FortDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.dossier.FortDossier — INHERITS → gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.dossier.FortDossier — INHERITS → gui.shared.gui_items.dossier.stats.FortDossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.GUIItem — DECLARES_METHOD → gui.shared.gui_items.dossier.GUIItem._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.GUIItem.innationID (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.GUIItem.intCD (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.GUIItem.intCDO (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.GUIItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.GUIItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.GUIItem.nationID (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.GUIItem.nationName (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.GUIItem.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.GUIItem.strCD (Runtime property descriptor)
- gui.shared.gui_items.dossier.GUIItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.dossier.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.dossier.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.dossier.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.dossier.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.dossier.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.dossier.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.dossier.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.update (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.dossier.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_PROPERTY → gui.shared.gui_items.dossier.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.gui_items.dossier.ILobbyContext — DECLARES_PROPERTY → gui.shared.gui_items.dossier.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.gui_items.dossier.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getState (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getTier (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — DECLARES_METHOD → gui.shared.gui_items.dossier.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.gui_items.dossier.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.dossier.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.shared.gui_items.dossier.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.browser_customtitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.classesShort (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.contextmenu (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.datetime_months (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.datetime_months_full (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.datetime_months_short (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.denunciation (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.header_level (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.header_vehicletype (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.internetProviderName (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.internetProviderTariff (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.levels (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.levels_roman (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.loading_battletypes (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.nations (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.tank_params (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — DECLARES_METHOD → gui.shared.gui_items.dossier.MENU.tankmen (Runtime class dictionary)
- gui.shared.gui_items.dossier.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__formatValueForUI (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__getBattlesLeftOnPremiumVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__getCurrentSkillIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__getNextSkillBattlesLeft (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__isNewSkillReady (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__packStat (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.TankmanDossier._TankmanDossier__packWotPlus (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.TankmanDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.TankmanDossier._getStudyingBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.TankmanDossier.getAvgXP (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.TankmanDossier.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.TankmanDossier.getStats (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.TankmanDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.TankmanDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.dossier.TankmanDossier — INHERITS → gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.dossier.TankmanDossier — INHERITS → gui.shared.gui_items.dossier.stats.TankmanDossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman._buildSkills (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman._equippedSkinID (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.availableSkills (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.bonusRoles (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.canLearnSkills (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.getDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.getKpi (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.getVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.hasNewSkill (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.isRestorable (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.isSearchableByName (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.rebuildSkills (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.roles (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_METHOD → gui.shared.gui_items.dossier.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.bonusSkills (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.combinedRoles (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.descriptor (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.dismissedAt (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.earnedSkills (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.firstUserName (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.freeSkills (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.fullUserName (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.icon (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.iconRank (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.invID (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.isDismissed (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.isFemale (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.isInNativeTank (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.isInSkin (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.isInTank (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.isUntrained (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.lastUserName (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.loreDescription (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.nationID (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.newSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.rankUserName (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.realRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.role (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.roleLevel (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.roleUserName (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.skillRoles (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.skills (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.skillsCount (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.skillsInProgress (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.skillsLevels (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.skillsMap (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.skin (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.skinID (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.vehicleDescr (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.vehicleInvID (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.dossier.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.shared.gui_items.dossier.Tankman — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.dossier.VehicleDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.VehicleDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.dossier.VehicleDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.VehicleDossier.getCompactDescriptor (Runtime class dictionary)
- gui.shared.gui_items.dossier.VehicleDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.VehicleDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.dossier.VehicleDossier — DECLARES_METHOD → gui.shared.gui_items.dossier.VehicleDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.dossier.VehicleDossier — INHERITS → gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.dossier.VehicleDossier — INHERITS → gui.shared.gui_items.dossier.stats.VehicleDossierStats (Runtime class __bases__)
- gui.shared.gui_items.dossier._Dossier — DECLARES_METHOD → gui.shared.gui_items.dossier._Dossier.getBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier._Dossier — DECLARES_METHOD → gui.shared.gui_items.dossier._Dossier.getDossierDescr (Runtime class dictionary)
- gui.shared.gui_items.dossier._Dossier — DECLARES_METHOD → gui.shared.gui_items.dossier._Dossier.getDossierType (Runtime class dictionary)
- gui.shared.gui_items.dossier._Dossier — DECLARES_METHOD → gui.shared.gui_items.dossier._Dossier.getPlayerDBID (Runtime class dictionary)
- gui.shared.gui_items.dossier._Dossier — DECLARES_METHOD → gui.shared.gui_items.dossier._Dossier.getRecordValue (Runtime class dictionary)
- gui.shared.gui_items.dossier._Dossier — DECLARES_METHOD → gui.shared.gui_items.dossier._Dossier.isCurrentUser (Runtime class dictionary)
- gui.shared.gui_items.dossier._Dossier — DECLARES_METHOD → gui.shared.gui_items.dossier._Dossier.isInRoaming (Runtime class dictionary)
- gui.shared.gui_items.dossier._Dossier — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.dossier — IMPORTS → dossiers2 (Runtime module namespace reference)
- gui.shared.gui_items.dossier — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- gui.shared.gui_items.dossier — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.dossier — IMPORTS → gui.shared.gui_items.dossier.achievements (Runtime module namespace reference)
- gui.shared.gui_items.dossier — IMPORTS → gui.shared.gui_items.dossier.factories (Runtime module namespace reference)
- gui.shared.gui_items.dossier — IMPORTS → gui.shared.gui_items.dossier.stats (Runtime module namespace reference)
- gui.shared.gui_items.dossier — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.dossier — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.dossier — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.shared.gui_items.dossier — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.shared.gui_items.dossier — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:06Z | runtime_introspection | Read-only REPL inventory: 299 symbols and 310 relationships.
