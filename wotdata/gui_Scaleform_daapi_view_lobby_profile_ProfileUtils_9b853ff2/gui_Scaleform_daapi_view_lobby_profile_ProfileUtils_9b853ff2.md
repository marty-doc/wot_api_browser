# gui.Scaleform.daapi.view.lobby.profile.ProfileUtils runtime API

- Module: gui.Scaleform.daapi.view.lobby.profile.ProfileUtils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:33:08Z
- Symbols: 186
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 77, 
  "attribute_names": [
    "AVERAGE_SECTION_FALLOUT_FIELDS", 
    "AVERAGE_SECTION_FIELDS", 
    "BATTLE_ROYALE_SECTION_FIELDS", 
    "BATTLE_ROYALE_STATISTICS_LAYOUT", 
    "BATTLE_ROYALE_VEHICLE_STATISTICS_LAYOUT", 
    "BR_AVERAGE_SECTION_FIELDS", 
    "BR_RECORD_SECTION_FIELDS", 
    "BR_VEHICLE_RECORD_SECTION_FIELDS", 
    "COMMON_SECTION_FALLOUT_FIELDS", 
    "COMMON_SECTION_FIELDS", 
    "DetailedStatisticsUtils", 
    "FALLOUT_STATISTICS_LAYOUT", 
    "HeaderItemsTypes", 
    "IItemsCache", 
    "ILobbyContext", 
    "LOG_ERROR", 
    "PROFILE", 
    "ProfileUtils", 
    "RECORD_SECTION_FALLOUT_FIELDS", 
    "RECORD_SECTION_FIELDS", 
    "STATISTICS_LAYOUT", 
    "_AbstractField", 
    "_ArmorusingField", 
    "_AssistedStunDmgField", 
    "_AveragePositionBR", 
    "_AverageVehicleLevelBR", 
    "_AvgAssistedStunDmgField", 
    "_AvgDestroyedField", 
    "_AvgDmgField", 
    "_AvgEnemiesSpottedField", 
    "_AvgHealthRepairField", 
    "_AvgReceivedDmgField", 
    "_AvgStunNumberField", 
    "_BattleRoyaleBattlesCountField", 
    "_BattleRoyaleWinsEfficiencyField", 
    "_BattlesCountField", 
    "_CapturePointsField", 
    "_DamageCoefficientField", 
    "_DestructionCoefficientField", 
    "_DroppedPointsField", 
    "_FalloutStatsBlock", 
    "_HitsField", 
    "_MaxBattleDamageBR", 
    "_MaxBattleDamageVehicleBR", 
    "_MaxBattleFragsBR", 
    "_MaxBattleFragsVehicleBR", 
    "_MaxBattleXPBR", 
    "_MaxBattleXPVehicleBR", 
    "_MaxDamageField", 
    "_MaxDestroyedField", 
    "_MaxVehicleStatsBlock", 
    "_MaxXPField", 
    "_OnlyAccountField", 
    "_OnlyTechniqueField", 
    "_StunFieldMixin", 
    "_StunNumberField", 
    "_SurvivalField", 
    "_TotalVehiclesField", 
    "_VehiclesStatsBlock", 
    "_WinsEfficiencyField", 
    "_WinsField", 
    "_avgAssignedDmgField", 
    "_avgDetectedField", 
    "_avgExpField", 
    "_emptyField", 
    "_flagsAbsorbedField", 
    "_flagsDeliveredField", 
    "_maxWinPointsField", 
    "_totalVehiclesField", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "division", 
    "getProfileCommonInfo", 
    "i18n", 
    "style", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDetailedDataObject", 
    "getStatistics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils.getDetailedDataObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "label", 
      "value", 
      "tooltip", 
      "tooltipData"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils.getStatistics

- Kind: method
- Signature: (targetData, isCurrentUser, layout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "targetData", 
      "isCurrentUser", 
      "layout"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.HeaderItemsTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMMON", 
    "RATIO", 
    "VALUES", 
    "VALUE_PREFIX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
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

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 693, 
  "attribute_names": [
    "PROFILE_DROPDOWN_BATTLESTYPE", 
    "PROFILE_DROPDOWN_EXISTENCE", 
    "PROFILE_DROPDOWN_LABELS_ALL", 
    "PROFILE_DROPDOWN_LABELS_BATTLEROYALESOLO", 
    "PROFILE_DROPDOWN_LABELS_BATTLEROYALESQUAD", 
    "PROFILE_DROPDOWN_LABELS_CLAN", 
    "PROFILE_DROPDOWN_LABELS_COMP7", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_DRAGON", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_GRIFFIN", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_MANTICORE", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_PEGASUS", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_1", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_2", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_3", 
    "PROFILE_DROPDOWN_LABELS_ENUM", 
    "PROFILE_DROPDOWN_LABELS_EPICRANDOM", 
    "PROFILE_DROPDOWN_LABELS_FALLOUT", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS_BATTLES", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS_SORTIES", 
    "PROFILE_DROPDOWN_LABELS_HISTORICAL", 
    "PROFILE_DROPDOWN_LABELS_RANDOM", 
    "PROFILE_DROPDOWN_LABELS_RANKED", 
    "PROFILE_DROPDOWN_LABELS_RANKED_10X10", 
    "PROFILE_DROPDOWN_LABELS_STATICTEAM", 
    "PROFILE_DROPDOWN_LABELS_STATICTEAM_SEASON", 
    "PROFILE_DROPDOWN_LABELS_TEAM", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF_HEADER", 
    "PROFILE_PARAMS_TO

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE.get_ranked_season_lbl

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PROFILE.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE.profile_dropdown_labels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PROFILE.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "PERCENT_SYMBOL", 
    "UNAVAILABLE_SYMBOL", 
    "UNAVAILABLE_VALUE", 
    "VIEW_TYPE_CHARTS", 
    "VIEW_TYPE_TABLE", 
    "VIEW_TYPE_TABLES", 
    "createToolTipData", 
    "formatEfficiency", 
    "formatFloatPercent", 
    "getAvailableValueStr", 
    "getAvgDamageBlockedValue", 
    "getEfficiencyPercent", 
    "getFormattedWinsEfficiency", 
    "getIconPath", 
    "getLabelDataObject", 
    "getLabelViewTypeDataObject", 
    "getRecordTooltipDataByVehicle", 
    "getTotalBattlesHeaderParam", 
    "getValueOrUnavailable", 
    "getVehicleRecordTooltipData", 
    "itemsCache", 
    "packLditItemData", 
    "packProfileCommonInfo", 
    "packProfileDossierInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.createToolTipData

- Kind: method
- Signature: (bodyParamsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bodyParamsList"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1064, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.formatEfficiency

- Kind: method
- Signature: (coeff2, valueReceiveFunction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "coeff2", 
      "valueReceiveFunction"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.formatFloatPercent

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getAvailableValueStr

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getAvgDamageBlockedValue

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getEfficiencyPercent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "dividend", 
      "delimiter", 
      "unavailableValue"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getFormattedWinsEfficiency

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getIconPath

- Kind: method
- Signature: (icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "icon"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getLabelDataObject

- Kind: method
- Signature: (label, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "label", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getLabelViewTypeDataObject

- Kind: method
- Signature: (label, data, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "label", 
      "data", 
      "viewType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getRecordTooltipDataByVehicle

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getTotalBattlesHeaderParam

- Kind: method
- Signature: (targetData, description, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "targetData", 
      "description", 
      "tooltip"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getValueOrUnavailable

- Kind: method
- Signature: (targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getVehicleRecordTooltipData

- Kind: method
- Signature: (cls, getValueMethod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "getValueMethod"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.packLditItemData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "text", 
      "description", 
      "tooltip", 
      "icon", 
      "tooltipData"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.packProfileCommonInfo

- Kind: method
- Signature: (targetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.packProfileDossierInfo

- Kind: method
- Signature: (cls, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "targetData", 
      "accountDossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData", 
    "isVisible", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField._buildTooltipData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField.isVisible

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField._buildTooltipData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData", 
    "_getOtherStrings", 
    "_getSelfStrings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin", 
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField._getOtherStrings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField._getSelfStrings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AveragePositionBR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AveragePositionBR._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AveragePositionBR", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AverageVehicleLevelBR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AverageVehicleLevelBR._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AverageVehicleLevelBR", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildData", 
    "_getOtherStrings", 
    "_getSelfStrings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin", 
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField._getOtherStrings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField._getSelfStrings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDestroyedField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDestroyedField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDestroyedField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDmgField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDmgField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDmgField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgEnemiesSpottedField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgEnemiesSpottedField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgEnemiesSpottedField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgHealthRepairField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgHealthRepairField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgHealthRepairField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgReceivedDmgField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgReceivedDmgField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgReceivedDmgField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgStunNumberField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin", 
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgStunNumberField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgStunNumberField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleBattlesCountField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleBattlesCountField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleBattlesCountField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleWinsEfficiencyField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleWinsEfficiencyField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleWinsEfficiencyField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField._buildTooltipData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._CapturePointsField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._CapturePointsField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._CapturePointsField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField._buildTooltipData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField._buildTooltipData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DroppedPointsField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DroppedPointsField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DroppedPointsField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getAvgVictoryPoints", 
    "getDeathsCount", 
    "getFlagsAbsorbed", 
    "getFlagsDelivered", 
    "getVictoryPoints"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._BattleStatsBlock"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getAvgVictoryPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getDeathsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getFlagsAbsorbed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getFlagsDelivered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getVictoryPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._HitsField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._HitsField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._HitsField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR._buildTooltipData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageVehicleBR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageVehicleBR._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageVehicleBR", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR._buildTooltipData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsVehicleBR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsVehicleBR._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsVehicleBR", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR._buildTooltipData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPVehicleBR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPVehicleBR._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPVehicleBR", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField._buildTooltipData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField._buildTooltipData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getMaxDamageVehicle", 
    "getMaxFragsVehicle", 
    "getMaxXpVehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsMaxBlock"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock.getMaxDamageVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock.getMaxFragsVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock.getMaxXpVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildData", 
    "_buildTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField._buildTooltipData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isVisible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField.isVisible

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isVisible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField.isVisible

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isVisible", 
    "lobbyContext"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin.isVisible

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunNumberField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin", 
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunNumberField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunNumberField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._SurvivalField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._SurvivalField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._SurvivalField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._TotalVehiclesField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._TotalVehiclesField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._TotalVehiclesField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "VehiclesDossiersCut", 
    "_VehiclesDossiersCut", 
    "_getBattlesStats", 
    "_getVehDossiersCut", 
    "_packVehicle", 
    "getBattlesStats", 
    "getMarkOfMasteryForVehicle", 
    "getMarksOfMastery", 
    "getVehicles"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.stats._StatsBlockAbstract"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock._getBattlesStats

- Kind: method
- Signature: (self, availableRange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "availableRange"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock._getVehDossiersCut

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock._packVehicle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.getBattlesStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.getMarkOfMasteryForVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.getMarksOfMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/stats.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsEfficiencyField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsEfficiencyField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsEfficiencyField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_buildData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsField._buildData

- Kind: method
- Signature: (self, targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsField", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._avgAssignedDmgField

- Kind: function
- Signature: (targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._avgDetectedField

- Kind: function
- Signature: (targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._avgExpField

- Kind: function
- Signature: (targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._emptyField

- Kind: function
- Signature: (targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._flagsAbsorbedField

- Kind: function
- Signature: (targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._flagsDeliveredField

- Kind: function
- Signature: (targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._maxWinPointsField

- Kind: function
- Signature: (targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._totalVehiclesField

- Kind: function
- Signature: (targetData, isCurrentUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "targetData", 
      "isCurrentUser"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.getProfileCommonInfo

- Kind: function
- Signature: (userName, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "userName", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileUtils.py", 
    "first_line": 1156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils.getDetailedDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils.getStatistics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.DetailedStatisticsUtils — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.HeaderItemsTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE.get_ranked_season_lbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE.profile_dropdown_labels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.PROFILE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.createToolTipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.formatEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.formatFloatPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getAvailableValueStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getAvgDamageBlockedValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getEfficiencyPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getFormattedWinsEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getLabelDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getLabelViewTypeDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getRecordTooltipDataByVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getTotalBattlesHeaderParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getValueOrUnavailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.getVehicleRecordTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.packLditItemData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.packProfileCommonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils.packProfileDossierInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils.ProfileUtils — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._ArmorusingField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField._getOtherStrings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField._getSelfStrings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AssistedStunDmgField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AveragePositionBR — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AveragePositionBR._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AveragePositionBR — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AverageVehicleLevelBR — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AverageVehicleLevelBR._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AverageVehicleLevelBR — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField._getOtherStrings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField._getSelfStrings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgAssistedStunDmgField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDestroyedField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDestroyedField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDestroyedField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDmgField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDmgField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgDmgField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgEnemiesSpottedField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgEnemiesSpottedField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgEnemiesSpottedField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgHealthRepairField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgHealthRepairField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgHealthRepairField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgReceivedDmgField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgReceivedDmgField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgReceivedDmgField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgStunNumberField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgStunNumberField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgStunNumberField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AvgStunNumberField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleBattlesCountField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleBattlesCountField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleBattlesCountField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleWinsEfficiencyField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleWinsEfficiencyField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattleRoyaleWinsEfficiencyField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._BattlesCountField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._CapturePointsField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._CapturePointsField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._CapturePointsField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DamageCoefficientField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DestructionCoefficientField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DroppedPointsField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DroppedPointsField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._DroppedPointsField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getAvgVictoryPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getDeathsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getFlagsAbsorbed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getFlagsDelivered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock.getVictoryPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._FalloutStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._BattleStatsBlock (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._HitsField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._HitsField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._HitsField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageBR — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageVehicleBR — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageVehicleBR._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleDamageVehicleBR — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsBR — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsVehicleBR — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsVehicleBR._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleFragsVehicleBR — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPBR — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPVehicleBR — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPVehicleBR._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxBattleXPVehicleBR — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDamageField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxDestroyedField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock.getMaxDamageVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock.getMaxFragsVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock.getMaxXpVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxVehicleStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsMaxBlock (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField._buildTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._MaxXPField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunNumberField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunNumberField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunNumberField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyTechniqueField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunNumberField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._StunFieldMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._SurvivalField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._SurvivalField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._SurvivalField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._TotalVehiclesField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._TotalVehiclesField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._TotalVehiclesField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._OnlyAccountField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock._getBattlesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock._getVehDossiersCut (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock._packVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.getBattlesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.getMarkOfMasteryForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.getMarksOfMastery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock.getVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._VehiclesStatsBlock — INHERITS → gui.shared.gui_items.dossier.stats._StatsBlockAbstract (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsEfficiencyField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsEfficiencyField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsEfficiencyField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsField — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsField._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._WinsField — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileUtils._AbstractField (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils — IMPORTS → gui.battle_results.components.style (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileUtils — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:33:08Z | runtime_introspection | Read-only REPL inventory: 186 symbols and 184 relationships.
