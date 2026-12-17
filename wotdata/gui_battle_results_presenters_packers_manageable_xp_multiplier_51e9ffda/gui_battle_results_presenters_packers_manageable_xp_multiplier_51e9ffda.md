# gui.battle_results.presenters.packers.manageable_xp_multiplier runtime API

- Module: gui.battle_results.presenters.packers.manageable_xp_multiplier
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:19Z
- Symbols: 104
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.manageable_xp_multiplier

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "IBattleResultsPacker", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "ManageableXpMultiplier", 
    "PREMIUM_TYPE", 
    "PremiumXpBonusRestriction", 
    "WOT_PLUS_TIER_MAP", 
    "_RECORD", 
    "dependency", 
    "first", 
    "getAdditionalXPFactor10FromResult", 
    "getAdditionalXpBonusDiff", 
    "getAdditionalXpBonusStatus", 
    "getLeftAdditionalBonus", 
    "isAddXpBonusStatusAcceptable", 
    "isAdditionalXpBonusAvailable"
  ]
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker.updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "ctx", 
      "isFullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache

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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache"
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache"
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache"
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext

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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext"
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext", 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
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

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ManageableXpMultiplier__itemsCache", 
    "_ManageableXpMultiplier__lobbyContext", 
    "_ManageableXpMultiplier__wotPlusController", 
    "_getXpAdditionalBonusStatus", 
    "_updateLeftCount", 
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier._getXpAdditionalBonusStatus

- Kind: method
- Signature: (cls, arenaUniqueID, reusable, hasPremiumPlus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "arenaUniqueID", 
      "reusable", 
      "hasPremiumPlus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/manageable_xp_multiplier.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier._updateLeftCount

- Kind: method
- Signature: (cls, model, wasPremiumPlusInBattle, hasPremiumPlus, hasWotPlus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "wasPremiumPlusInBattle", 
      "hasPremiumPlus", 
      "hasWotPlus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/manageable_xp_multiplier.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/manageable_xp_multiplier.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier.updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "ctx", 
      "isFullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/manageable_xp_multiplier.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE.activePremium

- Kind: method
- Signature: (cls, premMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "premMask"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE.initialData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.PremiumXpBonusRestriction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEPRECATEDRESULTS", 
    "FASTEREDUCATIONCREWACTIVE", 
    "FASTEREDUCATIONCREWNOTACTIVE", 
    "INVALIDBATTLETYPE", 
    "ISAPPLIED", 
    "ISNOTVICTORY", 
    "NOCREW", 
    "NORESTRICTION", 
    "NOTAPPLYINGERROR", 
    "NOVEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier._RECORD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.getAdditionalXPFactor10FromResult

- Kind: function
- Signature: (result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/additional_bonuses.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.getAdditionalXpBonusDiff

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.getAdditionalXpBonusStatus

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.getLeftAdditionalBonus

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.isAddXpBonusStatusAcceptable

- Kind: function
- Signature: (status, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "status", 
      "_", 
      "__"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/additional_bonuses.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.manageable_xp_multiplier.isAdditionalXpBonusAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker.updateModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IBattleResultsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.fini (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.init (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.update (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache — DECLARES_PROPERTY → gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache — DECLARES_PROPERTY → gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.items (Runtime property descriptor)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache — DECLARES_PROPERTY → gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_PROPERTY → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — DECLARES_PROPERTY → gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getState (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getTier (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier._getXpAdditionalBonusStatus (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier._updateLeftCount (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier.updateModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.ManageableXpMultiplier — INHERITS → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE — DECLARES_METHOD → gui.battle_results.presenters.packers.manageable_xp_multiplier.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.battle_results.presenters.packers.manageable_xp_multiplier.PremiumXpBonusRestriction — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_results.presenters.packers.manageable_xp_multiplier._RECORD — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.manageable_xp_multiplier — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:19Z | runtime_introspection | Read-only REPL inventory: 104 symbols and 96 relationships.
