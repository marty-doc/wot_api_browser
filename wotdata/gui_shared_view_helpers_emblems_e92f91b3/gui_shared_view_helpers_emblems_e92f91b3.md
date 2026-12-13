# gui.shared.view_helpers.emblems runtime API

- Module: gui.shared.view_helpers.emblems
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:51Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### gui.shared.view_helpers.emblems

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ClanEmblemsHelper", 
    "EmblemSize", 
    "ILobbyContext", 
    "ImageHelper", 
    "IntEnum", 
    "absolute_import", 
    "clan_settings", 
    "dependency", 
    "getClanEmblemURL", 
    "partial", 
    "readLocalImage"
  ]
}

### gui.shared.view_helpers.emblems.ClanEmblemsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ClanEmblemsHelper__default", 
    "_ClanEmblemsHelper__makeRequest", 
    "getDefaultClanEmblem", 
    "onClanEmblem128x128Received", 
    "onClanEmblem16x16Received", 
    "onClanEmblem256x256Received", 
    "onClanEmblem32x32Received", 
    "onClanEmblem64x64Received", 
    "requestClanEmblem128x128", 
    "requestClanEmblem16x16", 
    "requestClanEmblem256x256", 
    "requestClanEmblem32x32", 
    "requestClanEmblem64x64"
  ], 
  "bases": [
    "gui.shared.image_helper.ImageHelper"
  ]
}

### gui.shared.view_helpers.emblems.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest

- Kind: method
- Signature: (self, clanDbID, size, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.getDefaultClanEmblem

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem128x128Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem16x16Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem256x256Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem32x32Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem64x64Received

- Kind: method
- Signature: (self, clanDbID, emblem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem128x128

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem16x16

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem256x256

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem32x32

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

### gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem64x64

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
}

### gui.shared.view_helpers.emblems.EmblemSize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "SIZE_128", 
    "SIZE_16", 
    "SIZE_256", 
    "SIZE_32", 
    "SIZE_64", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.shared.view_helpers.emblems.ILobbyContext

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

### gui.shared.view_helpers.emblems.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ILobbyContext"
}

### gui.shared.view_helpers.emblems.ImageHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getMemoryTexturePath", 
    "removeTextureFromMemory", 
    "requestImageByUrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.emblems.ImageHelper.getMemoryTexturePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ImageHelper"
}

### gui.shared.view_helpers.emblems.ImageHelper.removeTextureFromMemory

- Kind: method
- Signature: (textureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ImageHelper"
}

### gui.shared.view_helpers.emblems.ImageHelper.requestImageByUrl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.view_helpers.emblems.ImageHelper"
}

### gui.shared.view_helpers.emblems.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### gui.shared.view_helpers.emblems.getClanEmblemURL

- Kind: function
- Signature: (clanDbID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.view_helpers.emblems.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.view_helpers.emblems.readLocalImage

- Kind: function
- Signature: (path)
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

- gui.shared.view_helpers.emblems.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.emblems.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.emblems.ClanEmblemsHelper.getDefaultClanEmblem (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem128x128Received (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem16x16Received (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem256x256Received (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem32x32Received (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.emblems.ClanEmblemsHelper.onClanEmblem64x64Received (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem128x128 (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem16x16 (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem256x256 (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem32x32 (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper — DECLARES_METHOD → gui.shared.view_helpers.emblems.ClanEmblemsHelper.requestClanEmblem64x64 (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ClanEmblemsHelper — INHERITS → gui.shared.image_helper.ImageHelper (Runtime class __bases__)
- gui.shared.view_helpers.emblems.EmblemSize — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.update (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_METHOD → gui.shared.view_helpers.emblems.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_PROPERTY → gui.shared.view_helpers.emblems.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.view_helpers.emblems.ILobbyContext — DECLARES_PROPERTY → gui.shared.view_helpers.emblems.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.view_helpers.emblems.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.emblems.ImageHelper — DECLARES_METHOD → gui.shared.view_helpers.emblems.ImageHelper.getMemoryTexturePath (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ImageHelper — DECLARES_METHOD → gui.shared.view_helpers.emblems.ImageHelper.removeTextureFromMemory (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ImageHelper — DECLARES_METHOD → gui.shared.view_helpers.emblems.ImageHelper.requestImageByUrl (Runtime class dictionary)
- gui.shared.view_helpers.emblems.ImageHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.emblems.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.shared.view_helpers.emblems.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.view_helpers.emblems.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.emblems — IMPORTS → gui.clans.settings (Runtime module namespace reference)
- gui.shared.view_helpers.emblems — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:51Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 57 relationships.
